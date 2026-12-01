"""The transforms of a record over time, as arrays.

The tracks store the local transforms (relative to the parent) as recorded,
with the parent of each transform. World transforms are composed from them at
the queried time, as an object moves with its ancestors and when reparented.

Read once, the tracks give the local and world transforms of every transform
at any time in a few milliseconds, without decoding the frames up to it: for
analyses sampling many times (trajectories, gaze, distances). For the full
state of the scenes at a time (components, materials, events), use
RecordReader.frame_at.

Example:
    tracks = reader.transform_tracks()
    world = tracks.world_matrices_at(time_ns)
    for i in np.flatnonzero(tracks.local_at(time_ns).alive):
        print(tracks.names[i], world[i, :3, 3])  # World position.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, NamedTuple
from uuid import UUID

import numpy as np

from plume.decoder.sample_stream_reader import SampleStreamReader
from plume.sample.unity.frame_pb2 import Frame as FrameSample
from plume.sample.unity.game_object_pb2 import (
    GameObjectCreate,
    GameObjectDestroy,
    GameObjectUpdate,
)
from plume.sample.unity.transform_pb2 import (
    TransformCreate,
    TransformDestroy,
    TransformUpdate,
)
from plume.sample.unity.ui.rect_transform_pb2 import (
    RectTransformCreate,
    RectTransformDestroy,
    RectTransformUpdate,
)

NEVER_NS = np.iinfo(np.int64).max
NULL_GUID = UUID(int=0)


class LocalTransforms(NamedTuple):
    """The local transforms at a time, row i for the transform i of the tracks.

    Local transforms are relative to the parent. The rows of the transforms
    not alive at that time are meaningless.

    Attributes:
        position: (T, 3) local positions.
        rotation: (T, 4) local rotations, as x y z w quaternions.
        scale: (T, 3) local scales.
        parent: (T,) index of the parent transform, -1 for a root.
        alive: (T,) whether the transform exists at that time.
    """

    position: np.ndarray
    rotation: np.ndarray
    scale: np.ndarray
    parent: np.ndarray
    alive: np.ndarray


@dataclass(frozen=True, eq=False)
class TransformTracks:
    """The local transforms of every transform of a record over time.

    Transform i is described by the i-th item of the per-transform
    attributes. Each row holds the full local transform (relative to the
    parent) of a transform after one of its changes; rows are sorted by
    transform, then time. World transforms are given by world_matrices_at.

    Attributes:
        guids: Guid of each transform.
        game_object_guids: Guid of the game object of each transform.
        names: Last recorded name of the game object of each transform.
        created_ns: Time of the creation of each transform.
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

    guids: List[UUID]
    game_object_guids: List[UUID]
    names: List[str]
    created_ns: np.ndarray
    destroyed_ns: np.ndarray
    row_transform: np.ndarray
    row_time_ns: np.ndarray
    row_position: np.ndarray
    row_rotation: np.ndarray
    row_scale: np.ndarray
    row_parent: np.ndarray

    def local_at(self, time_ns: int) -> LocalTransforms:
        """Returns the local transforms of every transform at a time.

        Args:
            time_ns: Time since the start of the record, in nanoseconds.

        Returns:
            The local transforms after the last change at or before the
            time, and which transforms are alive.
        """
        n_transforms = len(self.guids)
        transforms = np.arange(n_transforms)
        start_ns = self.row_time_ns.min(initial=0)
        span = self.row_time_ns.max(initial=0) - start_ns + 2
        # One search for all transforms: rows are sorted by transform then
        # time, hence by this key.
        keys = self.row_transform * span + (self.row_time_ns - start_ns)
        query = transforms * span + np.clip(time_ns - start_ns, -1, span - 2)
        rows = np.searchsorted(keys, query, side="right") - 1
        rows_in_range = np.clip(rows, 0, None)
        found = (rows >= 0) & (self.row_transform[rows_in_range] == transforms)
        alive = (
            found
            & (self.created_ns <= time_ns)
            & (time_ns < self.destroyed_ns)
        )
        return LocalTransforms(
            self.row_position[rows_in_range],
            self.row_rotation[rows_in_range],
            self.row_scale[rows_in_range],
            np.where(found, self.row_parent[rows_in_range], -1),
            alive,
        )

    def world_matrices_at(self, time_ns: int) -> np.ndarray:
        """Returns the world matrices of every transform at a time.

        The local transforms at that time are composed along the hierarchy
        at that time.

        Args:
            time_ns: Time since the start of the record, in nanoseconds.

        Returns:
            (T, 4, 4) matrices from the local space of each transform to the
            world space, as Transform.world_matrix: NaN for the transforms
            that are not alive. The world position of transform i is
            matrices[i, :3, 3].
        """
        local = self.local_at(time_ns)
        local_matrices = trs_matrices(
            local.position, local.rotation, local.scale
        )
        world = np.full_like(local_matrices, np.nan)
        depths = hierarchy_depths(local.parent)
        for depth in range(depths.max(initial=-1) + 1):
            rows = np.flatnonzero(local.alive & (depths == depth))
            if depth == 0:
                world[rows] = local_matrices[rows]
            else:
                parents = local.parent[rows]
                world[rows] = world[parents] @ local_matrices[rows]
        return world


def trs_matrices(
    position: np.ndarray, rotation: np.ndarray, scale: np.ndarray
) -> np.ndarray:
    """Returns the matrices of transforms, as Transform.world_matrix.

    Args:
        position: (N, 3) translations.
        rotation: (N, 4) rotations, as x y z w quaternions.
        scale: (N, 3) scales.

    Returns:
        (N, 4, 4) matrices scaling, then rotating, then translating a point.
    """
    x, y, z, w = rotation.T
    rotations = np.stack(
        [
            w * w + x * x - y * y - z * z,
            2 * (x * y - w * z),
            2 * (x * z + w * y),
            2 * (x * y + w * z),
            w * w - x * x + y * y - z * z,
            2 * (y * z - w * x),
            2 * (x * z - w * y),
            2 * (y * z + w * x),
            w * w - x * x - y * y + z * z,
        ],
        axis=-1,
    ).reshape(-1, 3, 3)
    matrices = np.zeros((len(position), 4, 4))
    matrices[:, :3, :3] = rotations * scale[:, np.newaxis, :]
    matrices[:, :3, 3] = position
    matrices[:, 3, 3] = 1
    return matrices


def hierarchy_depths(parent: np.ndarray) -> np.ndarray:
    """Returns the depth of each node of a forest.

    Args:
        parent: (N,) index of the parent of each node, -1 for a root.

    Returns:
        (N,) depth of each node, 0 for a root.
    """
    depths = np.zeros(len(parent), dtype=np.int64)
    ancestors = parent.copy()
    for _ in range(len(parent)):
        has_ancestor = ancestors >= 0
        if not has_ancestor.any():
            break
        depths[has_ancestor] += 1
        ancestors[has_ancestor] = parent[ancestors[has_ancestor]]
    return depths


_CREATES = (GameObjectCreate, TransformCreate, RectTransformCreate)
_UPDATES = (TransformUpdate, RectTransformUpdate)
_DESTROYS = (GameObjectDestroy, TransformDestroy, RectTransformDestroy)
_TYPES = {
    t.DESCRIPTOR.full_name: t
    for t in (*_CREATES, *_UPDATES, *_DESTROYS, GameObjectUpdate)
}


def read_transform_tracks(filepath: str) -> TransformTracks:
    """Reads the transform tracks of a record.

    One pass over the record decodes only the transform and game object
    samples of its frames.

    Args:
        filepath: The record file.

    Returns:
        The tracks of every transform of the record.
    """
    tracks = _TrackBuilder()
    with SampleStreamReader.open(filepath) as reader:
        while True:
            frame, time_ns = reader.parse_next(FrameSample)
            if frame is None:
                break
            for data in frame.data:
                message_type = _TYPES.get(data.type_url.rsplit("/", 1)[-1])
                if message_type is not None:
                    tracks.add(message_type.FromString(data.value), time_ns)
    return tracks.build()


class _TrackBuilder:
    def __init__(self):
        self._index = {}
        self._guids = []
        self._game_object_guids = []
        self._created_ns = []
        self._destroyed_ns = []
        # Current local transform: position, rotation, scale, parent.
        self._states = []
        self._names = {}
        self._rows = []

    def add(self, message, time_ns: int):
        if isinstance(message, GameObjectUpdate):
            if message.HasField("name"):
                self._names[message.id.guid] = message.name
            return

        if isinstance(message, (GameObjectCreate, GameObjectDestroy)):
            transform = self._transform(
                message.id.transform_guid, message.id.guid
            )
        else:
            transform = self._transform(
                message.component.guid, message.component.game_object.guid
            )

        if isinstance(message, _DESTROYS):
            self._destroyed_ns[transform] = time_ns
            return

        if isinstance(message, _CREATES):
            # Keyframes record the creations of live transforms again.
            alive = self._created_ns[transform] is not None
            if alive and self._destroyed_ns[transform] == NEVER_NS:
                return
            # shortcut: one lifetime per transform, a recreated transform
            # is alive since its first creation; split its rows into
            # lifetimes if a record reuses guids.
            self._destroyed_ns[transform] = NEVER_NS
        else:
            self._update(transform, message)

        if self._created_ns[transform] is None:
            self._created_ns[transform] = time_ns
        self._rows.append((transform, time_ns, *self._states[transform]))

    def _transform(self, guid: str, game_object_guid: str) -> int:
        transform = self._index.get(guid)
        if transform is None:
            transform = self._index[guid] = len(self._guids)
            self._guids.append(guid)
            self._game_object_guids.append(game_object_guid)
            self._created_ns.append(None)
            self._destroyed_ns.append(NEVER_NS)
            self._states.append([(0, 0, 0), (0, 0, 0, 1), (1, 1, 1), -1])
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
            state[3] = (
                -1
                if UUID(parent.guid) == NULL_GUID
                else self._transform(parent.guid, parent.game_object.guid)
            )

    def build(self) -> TransformTracks:
        rows = sorted(self._rows, key=lambda row: (row[0], row[1]))
        return TransformTracks(
            guids=[UUID(g) for g in self._guids],
            game_object_guids=[UUID(g) for g in self._game_object_guids],
            names=[self._names.get(g, "") for g in self._game_object_guids],
            created_ns=np.array(
                [NEVER_NS if t is None else t for t in self._created_ns],
                dtype=np.int64,
            ),
            destroyed_ns=np.array(self._destroyed_ns, dtype=np.int64),
            row_transform=np.array([r[0] for r in rows], dtype=np.int64),
            row_time_ns=np.array([r[1] for r in rows], dtype=np.int64),
            row_position=np.array([r[2] for r in rows]).reshape(-1, 3),
            row_rotation=np.array([r[3] for r in rows]).reshape(-1, 4),
            row_scale=np.array([r[4] for r in rows]).reshape(-1, 3),
            row_parent=np.array([r[5] for r in rows], dtype=np.int64),
        )
