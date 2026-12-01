"""The local transforms of a record over time, as arrays, to get the layout
of every transform at any time without decoding the frames up to it."""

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
    """The local transforms at a time, one row per transform of the tracks.

    Transforms not alive at that time have no meaningful values.
    """

    position: np.ndarray  # (T, 3)
    rotation: np.ndarray  # (T, 4), x y z w
    scale: np.ndarray  # (T, 3)
    parent: np.ndarray  # (T,), index of the parent transform, -1 for none
    alive: np.ndarray  # (T,), bool


@dataclass(frozen=True, eq=False)
class TransformTracks:
    """The local transforms of every transform of a record over time.

    Each row holds the full local transform after a change, rows sorted by
    transform then time.
    """

    guids: List[UUID]
    game_object_guids: List[UUID]
    # Last recorded name of the game object.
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
        """Returns the local transforms after the last change at or before
        the time."""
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
        """Returns the (T, 4, 4) world matrices at the time, NaN for the
        transforms not alive or under one that is not."""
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
    """Returns the (N, 4, 4) matrices translating, rotating (x y z w
    quaternions) then scaling, as Transform.world_matrix does."""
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
    """Returns the depth of each node of a forest given by parent indices,
    -1 for roots: 0 for a root."""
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
    """Reads the transform tracks of a record in a single pass, decoding only
    the transform and game object samples of its frames."""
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
