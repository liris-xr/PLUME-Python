from __future__ import annotations

from typing import TYPE_CHECKING, List, NamedTuple, Optional, Tuple, Union
from uuid import UUID

import numpy as np
import pandas as pd
from google.protobuf.message import Message

from plume.objects import NS_PER_S, select, select_one
from plume.proxy.state import HasState
from plume.proxy.unity.asset_collection import AssetCollection
from plume.proxy.unity.game_object_collection import GameObjectCollection
from plume.proxy.unity.scene import Scene
from plume.proxy.unity.scene_collection import SceneCollection
from plume.proxy.unity.xritk_interaction_collection import (
    XRITKInteractionCollection,
)

if TYPE_CHECKING:
    from plume.decoder.declarations import Declarations
    from plume.proxy.unity.component import Component
    from plume.proxy.unity.component.transform import Transform
    from plume.proxy.unity.game_object import GameObject


class ComponentEvent(NamedTuple):
    """An event of a component, e.g. a button click.

    The component is None when it was not recorded, e.g. when created and
    destroyed in the frame.
    """

    component: Optional[Component]
    data: Message


class Frame(HasState):
    """The state of the record after a frame.

    Its states hold the global samples: settings, lightmaps, time steps.
    """

    _time_ns: int
    _frame_number: int
    _scenes: SceneCollection
    _active_scene: Optional[Scene]
    _game_objects: GameObjectCollection
    _assets: AssetCollection
    _xritk_interactions: XRITKInteractionCollection
    _events: List[ComponentEvent]
    # Applied once the whole frame is decoded.
    _pending_sibling_indices: List[Tuple[Transform, int]]

    def __init__(self, declarations: Declarations):
        # Resolve the ids of the decoded samples.
        self._declarations = declarations
        self._time_ns = 0
        self._frame_number = 0
        self._scenes = SceneCollection()
        self._active_scene = None
        self._game_objects = GameObjectCollection()
        # Every component by guid, to find it without its game object.
        self._components = {}
        self._assets = AssetCollection()
        self._xritk_interactions = XRITKInteractionCollection()
        self._events = []
        self._states = {}
        self._pending_sibling_indices = []

    @property
    def frame_number(self) -> int:
        return self._frame_number

    @property
    def scenes(self) -> SceneCollection:
        return self._scenes

    @property
    def active_scene(self) -> Optional[Scene]:
        return self._active_scene

    @property
    def game_objects(self) -> GameObjectCollection:
        """Every game object, whatever its scene."""
        return self._game_objects

    @property
    def assets(self) -> AssetCollection:
        return self._assets

    @property
    def xritk_interactions(self) -> XRITKInteractionCollection:
        return self._xritk_interactions

    @property
    def events(self) -> List[ComponentEvent]:
        """The events of the components during the frame."""
        return self._events.copy()

    @property
    def time(self) -> float:
        """The time of the frame, in seconds since the start of the
        record."""
        return self._time_ns / NS_PER_S

    def objects(
        self,
        query: Optional[Union[str, UUID]] = None,
        *,
        tag: Optional[str] = None,
        component: Optional[str] = None,
    ) -> List[GameObject]:
        """The game objects matching every given criterion.

        Args:
            query: A guid, or a name or path, with * and ? wildcards within
                names and ** for any number of names in a path: "Head" (any
                object named Head), "Player/Head" (a Head whose parent is
                named Player), "/XR Origin/**/Head" (a Head under the root XR
                Origin).
            tag: The tag of the objects.
            component: The type name of one of their components, e.g.
                "Light".
        """
        return [
            g
            for g in select(self._game_objects, query, tag=tag)
            if component is None or g.component(component) is not None
        ]

    def object(self, query: Union[str, UUID]) -> GameObject:
        """The only game object matching a query (see objects()).

        Raises:
            ObjectNotFound: If no object matches, with the closest names.
            AmbiguousObject: If several objects match, with their paths.
        """
        return select_one(
            list(self._game_objects), query, lambda g: f"{g.path!r} ({g.guid})"
        )

    def to_df(self) -> pd.DataFrame:
        """The game objects, one row each: guid, name, path, tag, layer,
        active, scene (name), components (type names), and world position
        x, y, z and rotation qx, qy, qz, qw."""
        rows = []
        for g in self._game_objects:
            pose = [np.nan] * 7
            if g.transform is not None:
                pose = [
                    *g.transform.world_matrix[:3, 3],
                    *g.transform.world_rotation.numpy(),
                ]
            rows.append(
                [
                    g.guid,
                    g.name,
                    g.path,
                    g.tag,
                    g.layer,
                    g.active,
                    g.scene.name if g.scene else None,
                    tuple(c.type_name for c in g.components),
                    *pose,
                ]
            )
        columns = ["guid", "name", "path", "tag", "layer", "active", "scene"]
        columns += ["components", "x", "y", "z", "qx", "qy", "qz", "qw"]
        return pd.DataFrame(rows, columns=columns)

    def __repr__(self):
        scenes = [scene.name for scene in self._scenes]
        return (
            f"Frame(frame_number={self._frame_number}, scenes={scenes}, "
            f"time={self.time})"
        )
