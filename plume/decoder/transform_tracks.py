"""The transforms of a record over time, as arrays.

The tracks store the local transforms (relative to the parent) as recorded,
with the parent of each transform, and what identifies each game object: its
name, path, tag, layer and components. World transforms are composed from them at
the queried times, as an object moves with its ancestors and when reparented.
"""

from __future__ import annotations

import functools
from dataclasses import dataclass
from typing import NamedTuple
from uuid import UUID
from warnings import warn

import numpy as np

from plume.decoder.declarations import Declaration, Declarations, Identifier
from plume.decoder.frame.generic import Kind, classify, type_name_of
from plume.decoder.sample_stream_reader import (
    SampleStreamReader,
    all_message_types,
)
from plume.proxy.common.quaternion import quaternion_products
from plume.proxy.unity.component.transform import trs_matrices
from plume.sample.unity.frame_pb2 import Frame as FrameSample
from plume.sample.unity.game_object_pb2 import (
    GameObjectCreate,
    GameObjectDestroy,
    GameObjectUpdate,
)
from plume.sample.unity.identifiers_pb2 import ComponentIdentifier
from plume.sample.unity.transform_pb2 import TransformDestroy, TransformUpdate
from plume.sample.unity.ui.rect_transform_pb2 import (
    RectTransformDestroy,
    RectTransformUpdate,
)

NEVER_NS = np.iinfo(np.int64).max


class LocalTransforms(NamedTuple):
    """Local transforms, relative to the parent.

    Attributes:
        position: (N, 3) local positions.
        rotation: (N, 4) local rotations, as x y z w quaternions.
        scale: (N, 3) local scales.
        parent: (N,) index of the parent transform, -1 for a root.
        alive: (N,) whether the transform exists. The other values of the
            transforms not alive are meaningless.
    """

    position: np.ndarray
    rotation: np.ndarray
    scale: np.ndarray
    parent: np.ndarray
    alive: np.ndarray


@dataclass(frozen=True, eq=False)
class TransformTracks:
    """The transforms of the game objects of a record over time.

    Transform i is described by the i-th item of the per-transform
    attributes. Each row holds the full local transform (relative to the
    parent) of a transform after one of its changes; rows are sorted by
    transform, then time.

    Attributes:
        frame_times_ns: Time of each frame.
        guids: Guid of each transform.
        game_object_guids: Guid of the game object of each transform.
        names: Name of the game object when it was created.
        paths: Path of the game object in the hierarchy when it was created,
            e.g. "XR Origin/Camera Offset/Main Camera".
        tags: Tag of the game object when it was created.
        layers: Layer of the game object when it was created.
        components: Type names of the components of the game object.
        created_ns: Time of the creation of each transform, or the maximum
            int64 for a transform only referenced as a parent.
        destroyed_ns: Time of the destruction of each transform, or the
            maximum int64 if it is never destroyed.
        row_transform: (N,) index of the transform of each row.
        row_time_ns: (N,) time of each row.
        row_position: (N, 3) local position after the change.
        row_rotation: (N, 4) local rotation (x y z w) after the change.
        row_scale: (N, 3) local scale after the change.
        row_parent: (N,) index of the parent transform after the change, -1
            for a root.
    """

    frame_times_ns: np.ndarray
    guids: list[UUID]
    game_object_guids: list[UUID]
    names: list[str]
    paths: list[str]
    tags: list[str]
    layers: list[int]
    components: list[tuple[str, ...]]
    created_ns: np.ndarray
    destroyed_ns: np.ndarray
    row_transform: np.ndarray
    row_time_ns: np.ndarray
    row_position: np.ndarray
    row_rotation: np.ndarray
    row_scale: np.ndarray
    row_parent: np.ndarray

    def local_poses(
        self, transform: int, times_ns: np.ndarray
    ) -> LocalTransforms:
        """Returns the local transforms of a transform at the given times."""
        return self._local(np.full(len(times_ns), transform), times_ns)

    def world_poses(
        self, transform: int, times_ns: np.ndarray
    ) -> tuple[np.ndarray, np.ndarray]:
        """Returns the (N, 3) world positions and (N, 4) world rotations (x y z
        w) of a transform at the given times, NaN where it is not alive.

        As in Unity, the world rotation is the product of the local rotations
        of the transform and its ancestors, whatever their scales.
        """
        local = self.local_poses(transform, times_ns)
        matrices = trs_matrices(local.position, local.rotation, local.scale)
        rotations = local.rotation.astype(np.float64)
        parents = local.parent
        for _ in range(len(self.guids)):
            rows = np.flatnonzero(parents >= 0)
            if len(rows) == 0:
                break
            parent = self._local(parents[rows], times_ns[rows])
            matrices[rows] = (
                trs_matrices(parent.position, parent.rotation, parent.scale)
                @ matrices[rows]
            )
            rotations[rows] = quaternion_products(
                parent.rotation, rotations[rows]
            )
            parents[rows] = parent.parent
        positions = matrices[:, :3, 3].copy()
        positions[~local.alive] = np.nan
        rotations[~local.alive] = np.nan
        return positions, rotations

    @functools.cached_property
    def _row_keys(self) -> tuple[int, int, np.ndarray]:
        """The rows sorted by transform then time are sorted by the key
        transform * span + time - start_ns, for one search of many pairs."""
        start_ns = self.row_time_ns.min(initial=0)
        span = self.row_time_ns.max(initial=0) - start_ns + 2
        return (
            start_ns,
            span,
            self.row_transform * span + self.row_time_ns - start_ns,
        )

    def _local(
        self, transforms: np.ndarray, times_ns: np.ndarray
    ) -> LocalTransforms:
        """The local transforms of the transforms at the times, pairwise."""
        # The keys overflow numpy's default int32 on Windows.
        transforms = transforms.astype(np.int64)
        start_ns, span, keys = self._row_keys
        query = transforms * span + np.clip(times_ns - start_ns, -1, span - 2)
        rows = np.searchsorted(keys, query, side="right") - 1
        rows_in_range = np.clip(rows, 0, None)
        found = (rows >= 0) & (self.row_transform[rows_in_range] == transforms)
        alive = (
            found
            & (self.created_ns[transforms] <= times_ns)
            & (times_ns < self.destroyed_ns[transforms])
        )
        return LocalTransforms(
            self.row_position[rows_in_range],
            self.row_rotation[rows_in_range],
            self.row_scale[rows_in_range],
            np.where(found, self.row_parent[rows_in_range], -1),
            alive,
        )


def read_transform_tracks(
    filepath: str,
) -> tuple[TransformTracks, Declarations]:
    """Reads the transform tracks of a record, and every declaration of the
    record.

    One pass over the record decodes only the samples of its frames about
    game objects and transforms, and the creations of components.
    """
    types = _types()
    with SampleStreamReader.open(filepath) as reader:
        tracks = _TrackBuilder(reader.declarations)
        for time_ns, frame in reader.samples(FrameSample):
            tracks.frame_times_ns.append(time_ns)
            for data in frame.data:
                message_type = types.get(data.TypeName())
                if message_type is not None:
                    tracks.add(message_type.FromString(data.value), time_ns)
    return tracks.build(), reader.declarations


@functools.cache
def _types() -> dict[str, type]:
    types = [
        GameObjectCreate,
        GameObjectUpdate,
        GameObjectDestroy,
        TransformUpdate,
        RectTransformUpdate,
        TransformDestroy,
        RectTransformDestroy,
    ]
    types += [
        t
        for t in all_message_types()
        if classify(t.DESCRIPTOR) is Kind.COMPONENT_CREATE
    ]
    return {t.DESCRIPTOR.full_name: t for t in types}


class _TrackBuilder:
    def __init__(self, declarations: Declarations):
        self._declarations = declarations
        self.frame_times_ns = []
        self._index = {}
        self._guids = []
        self._game_object_guids = []
        self._created_ns = []
        self._destroyed_ns = []
        # Current local transform: position, rotation, scale, parent.
        self._states = []
        self._creation_parents = []
        # The first name, tag and layer of each game object.
        self._identities = {"name": {}, "tag": {}, "layer": {}}
        self._components: dict[str, list[str]] = {}
        # The columns of the rows; the vectors flattened.
        self._row_transforms = []
        self._row_times_ns = []
        self._row_positions = []
        self._row_rotations = []
        self._row_scales = []
        self._row_parents = []

    def add(self, message, time_ns: int):
        """Applies a sample; one referring to an undeclared id is skipped."""
        if isinstance(message, (TransformUpdate, RectTransformUpdate)):
            transform = self._transform_of(message.component)
            if transform is None:
                return
            self._update(transform, message)
            if time_ns == self._created_ns[transform]:
                self._creation_parents[transform] = self._states[transform][3]
            self._add_row(transform, time_ns)
        elif isinstance(message, GameObjectUpdate):
            game_object = self._declaration(message.id)
            if game_object is None:
                return
            for field, values in self._identities.items():
                if message.HasField(field):
                    values.setdefault(
                        game_object.guid, getattr(message, field)
                    )
        elif isinstance(message, GameObjectCreate):
            transform = self._game_object_transform(message)
            if transform is not None:
                self._create(transform, time_ns)
        elif isinstance(message, GameObjectDestroy):
            transform = self._game_object_transform(message)
            if transform is not None:
                self._destroyed_ns[transform] = time_ns
        elif isinstance(message, (TransformDestroy, RectTransformDestroy)):
            transform = self._transform_of(message.component)
            if transform is not None:
                self._destroyed_ns[transform] = time_ns
        else:
            guids = self._component_guids(message.component)
            if guids is None:
                return
            type_name = type_name_of(message.DESCRIPTOR)
            types = self._components.setdefault(guids[1], [])
            if type_name not in types:
                types.append(type_name)
            if type_name in ("Transform", "RectTransform"):
                self._create(self._transform(*guids), time_ns)

    def _create(self, transform: int, time_ns: int):
        if self._created_ns[transform] is not None:
            # Keyframes record the creations of live transforms again.
            if self._destroyed_ns[transform] == NEVER_NS:
                return
            # A destroyed transform created again starts a new lifetime.
            transform = self._new_transform(
                self._guids[transform], self._game_object_guids[transform]
            )
        self._add_row(transform, time_ns)

    def _add_row(self, transform: int, time_ns: int):
        if self._created_ns[transform] is None:
            self._created_ns[transform] = time_ns
        position, rotation, scale, parent = self._states[transform]
        self._row_transforms.append(transform)
        self._row_times_ns.append(time_ns)
        self._row_positions += position
        self._row_rotations += rotation
        self._row_scales += scale
        self._row_parents.append(parent)

    def _declaration(self, identifier: Identifier) -> Declaration | None:
        declaration = self._declarations.get(identifier)
        if declaration is None:
            warn("Samples refer to undeclared ids: skipped.")
        return declaration

    def _component_guids(
        self, component_id: ComponentIdentifier
    ) -> tuple[str, str] | None:
        """The guids of a component and of its game object, or None if
        either is undeclared."""
        # Called for every transform update: no _declaration() calls.
        component = self._declarations.get(component_id)
        game_object = (
            None
            if component is None
            else self._declarations.get(component.game_object)
        )
        if game_object is None:
            warn("Samples refer to undeclared ids: skipped.")
            return None
        return component.guid, game_object.guid

    def _game_object_transform(self, message) -> int | None:
        game_object = self._declaration(message.id)
        if game_object is None:
            return None
        return self._transform(game_object.transform_guid, game_object.guid)

    def _transform_of(self, component_id: ComponentIdentifier) -> int | None:
        guids = self._component_guids(component_id)
        return None if guids is None else self._transform(*guids)

    def _transform(self, guid: str, game_object_guid: str) -> int:
        transform = self._index.get(guid)
        if transform is None:
            transform = self._new_transform(guid, game_object_guid)
        return transform

    def _new_transform(self, guid: str, game_object_guid: str) -> int:
        """Adds a lifetime of a transform, the current one of its guid."""
        transform = self._index[guid] = len(self._guids)
        self._guids.append(guid)
        self._game_object_guids.append(game_object_guid)
        self._created_ns.append(None)
        self._destroyed_ns.append(NEVER_NS)
        self._states.append([(0, 0, 0), (0, 0, 0, 1), (1, 1, 1), -1])
        self._creation_parents.append(-1)
        return transform

    def _update(self, transform: int, message):
        state = self._states[transform]
        if message.HasField("local_position"):
            p = message.local_position
            state[0] = (p.x, p.y, p.z)
        if message.HasField("local_rotation"):
            r = message.local_rotation
            state[1] = (r.x, r.y, r.z, r.w)
        if message.HasField("local_scale"):
            s = message.local_scale
            state[2] = (s.x, s.y, s.z)
        if message.HasField("parent_transform"):
            parent = message.parent_transform
            parent_transform = (
                None if parent.id == 0 else self._transform_of(parent)
            )
            # As when decoding frames, an undeclared parent makes a root.
            state[3] = -1 if parent_transform is None else parent_transform

    def _path(self, transform: int) -> str:
        names = []
        for _ in range(len(self._guids)):
            game_object = self._game_object_guids[transform]
            names.append(self._identities["name"].get(game_object, ""))
            transform = self._creation_parents[transform]
            if transform < 0:
                break
        return "/".join(reversed(names))

    def build(self) -> TransformTracks:
        transforms = np.array(self._row_transforms, dtype=np.int64)
        times_ns = np.array(self._row_times_ns, dtype=np.int64)
        # By transform then time, in insertion order for equal keys.
        rows = np.lexsort((times_ns, transforms))
        guids = self._game_object_guids
        names, tags, layers = self._identities.values()
        return TransformTracks(
            frame_times_ns=np.array(self.frame_times_ns, dtype=np.int64),
            guids=[UUID(g) for g in self._guids],
            game_object_guids=[UUID(g) for g in guids],
            names=[names.get(g, "") for g in guids],
            paths=[self._path(t) for t in range(len(guids))],
            tags=[tags.get(g, "") for g in guids],
            layers=[layers.get(g, 0) for g in guids],
            components=[tuple(self._components.get(g, ())) for g in guids],
            created_ns=np.array(
                [NEVER_NS if t is None else t for t in self._created_ns],
                dtype=np.int64,
            ),
            destroyed_ns=np.array(self._destroyed_ns, dtype=np.int64),
            row_transform=transforms[rows],
            row_time_ns=times_ns[rows],
            row_position=np.reshape(self._row_positions, (-1, 3))[rows],
            row_rotation=np.reshape(self._row_rotations, (-1, 4))[rows],
            row_scale=np.reshape(self._row_scales, (-1, 3))[rows],
            row_parent=np.array(self._row_parents, dtype=np.int64)[rows],
        )
