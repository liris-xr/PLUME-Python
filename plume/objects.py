"""The game objects of a record, and how to select them."""

from __future__ import annotations

import difflib
import functools
import re
from dataclasses import dataclass, field
from typing import (
    TYPE_CHECKING,
    Callable,
    Iterable,
    List,
    Optional,
    Tuple,
    TypeVar,
    Union,
)
from uuid import UUID

import numpy as np
import pandas as pd

if TYPE_CHECKING:
    from plume.record import Record

NS_PER_S = 1_000_000_000
TRAJECTORY_COLUMNS = ["x", "y", "z", "qx", "qy", "qz", "qw"]
T = TypeVar("T")


class ObjectNotFound(LookupError):
    pass


class AmbiguousObject(LookupError):
    pass


@dataclass(frozen=True, eq=False)
class Object:
    """A game object over a record.

    Its name, path, tag, layer and components are those it was created with.

    Attributes:
        guid: Its guid, the same in every record of the same scene.
        name: Its name.
        path: Its path in the hierarchy, e.g. "XR Origin/Camera Offset/Main
            Camera".
        tag: Its tag.
        layer: Its layer, from 0 to 31.
        components: The type names of its components, e.g. ("Transform",
            "Light").
        created: When it was created, in seconds.
        destroyed: When it was destroyed, in seconds, or None.
    """

    guid: UUID
    name: str
    path: str
    tag: str
    layer: int
    components: Tuple[str, ...]
    created: float
    destroyed: Optional[float]
    _record: Record = field(repr=False)
    _transform: int = field(repr=False)

    def trajectory(
        self, *, local: bool = False, rate: Optional[float] = None
    ) -> pd.DataFrame:
        """The position and rotation of the object while it exists.

        Coordinates are Unity's: meters, left-handed, y up.

        Args:
            local: Whether relative to its parent, instead of in the world.
            rate: Samples per second, or None for a sample per recorded
                frame. A sample is the last recorded state at or before its
                time.

        Returns:
            Columns x, y, z and the rotation quaternion qx, qy, qz, qw,
            indexed by time.
        """
        times_ns = self._times_ns(rate)
        tracks = self._record._tracks
        if local:
            poses = tracks.local_poses(self._transform, times_ns)
            values = np.hstack([poses.position, poses.rotation])
        else:
            values = np.hstack(tracks.world_poses(self._transform, times_ns))
        return pd.DataFrame(
            values, index=_time_index(times_ns), columns=TRAJECTORY_COLUMNS
        )

    def distance_to(
        self, other: Union[Object, str], *, rate: Optional[float] = None
    ) -> pd.Series:
        """The distance between the world positions of the object and
        another (an object or a query) while both exist, in meters.

        Args:
            other: The other object, or a query selecting it.
            rate: Samples per second, or None for a sample per recorded
                frame.
        """
        if not isinstance(other, Object):
            other = self._record.object(other)
        times_ns = self._times_ns(rate)
        tracks = self._record._tracks
        positions, _ = tracks.world_poses(self._transform, times_ns)
        other_positions, _ = tracks.world_poses(other._transform, times_ns)
        distances = np.linalg.norm(positions - other_positions, axis=1)
        series = pd.Series(
            distances, index=_time_index(times_ns), name="distance"
        )
        return series.dropna()

    def _times_ns(self, rate: Optional[float]) -> np.ndarray:
        """The times of the samples while the object exists in the time
        window of the record."""
        start_ns, end_ns = self._record._window_ns()
        start_ns = max(start_ns, round(self.created * NS_PER_S))
        if self.destroyed is not None:
            end_ns = min(end_ns, round(self.destroyed * NS_PER_S) - 1)
        if rate is None:
            times_ns = self._record._tracks.frame_times_ns
            return times_ns[(times_ns >= start_ns) & (times_ns <= end_ns)]
        end_ns = min(end_ns, self._record._tracks.frame_times_ns[-1])
        step_ns = round(NS_PER_S / rate)
        return np.arange(start_ns, end_ns + 1, step_ns, dtype=np.int64)


def select(
    objects: Iterable[T],
    query: Optional[Union[str, UUID]] = None,
    *,
    tag: Optional[str] = None,
    component: Optional[str] = None,
) -> List[T]:
    """Returns the objects matching every given criterion.

    Args:
        objects: Objects with a guid, path, tag and components.
        query: A guid, or a name or path, with * and ? wildcards within names
            and ** for any number of names in a path: "Head" (any object
            named Head), "Player/Head" (a Head whose parent is named Player),
            "/XR Origin/**/Head" (a Head under the root XR Origin).
        tag: The tag of the objects.
        component: The type name of one of their components, e.g. "Light".
    """
    guid = _as_guid(query)
    pattern = None if query is None or guid else _path_pattern(str(query))
    return [
        o
        for o in objects
        if (guid is None or o.guid == guid)
        and (pattern is None or pattern.match(o.path))
        and (tag is None or o.tag == tag)
        and (component is None or component in o.components)
    ]


def select_one(
    objects: List[T],
    query: Union[str, UUID],
    description: Callable[[T], str],
) -> T:
    """Returns the only object matching a query.

    Raises:
        ObjectNotFound: If no object matches, with the closest names.
        AmbiguousObject: If several objects match, with their paths.
    """
    matches = select(objects, query)
    if len(matches) == 1:
        return matches[0]
    if not matches:
        names = sorted({o.path.rsplit("/", 1)[-1] for o in objects})
        close = difflib.get_close_matches(str(query), names)
        raise ObjectNotFound(f"No object {query!r}. Close names: {close}.")
    raise AmbiguousObject(
        f"{len(matches)} objects match {query!r}, give their path or guid: "
        + ", ".join(description(o) for o in matches)
    )


def _as_guid(query) -> Optional[UUID]:
    if isinstance(query, UUID):
        return query
    try:
        return UUID(query)
    except (TypeError, ValueError):
        return None


@functools.cache
def _path_pattern(query: str) -> re.Pattern:
    names = query.strip("/").split("/")
    parts = []
    for i, name in enumerate(names):
        if name == "**":
            parts.append(".+" if i == len(names) - 1 else "(?:[^/]+/)*")
            continue
        regex = "".join(
            "[^/]*" if c == "*" else "[^/]" if c == "?" else re.escape(c)
            for c in name
        )
        parts.append(regex if i == len(names) - 1 else regex + "/")
    prefix = "" if query.startswith("/") else "(?:.*/)?"
    return re.compile(prefix + "".join(parts) + "$")


def _time_index(times_ns: np.ndarray) -> pd.Index:
    return pd.Index(times_ns / NS_PER_S, name="time")
