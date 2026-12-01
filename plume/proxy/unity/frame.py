from __future__ import annotations
from plume.proxy.unity.game_object_collection import GameObjectCollection
from plume.proxy.unity.scene import Scene
from plume.proxy.unity.scene_collection import SceneCollection
from plume.proxy.unity.asset_collection import AssetCollection
from plume.proxy.unity.xritk_interaction_collection import (
    XRITKInteractionCollection,
)
from plume.proxy.state import HasState
from google.protobuf.message import Message
from typing import List, NamedTuple, Optional, Tuple, TYPE_CHECKING

if TYPE_CHECKING:
    from plume.proxy.unity.component import Component
    from plume.proxy.unity.component.transform import Transform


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

    def __init__(
        self,
        time_ns: int = 0,
        frame_number: int = 0,
        scenes: Optional[SceneCollection] = None,
        assets: Optional[AssetCollection] = None,
        xritk_interactions: Optional[XRITKInteractionCollection] = None,
    ):
        self._time_ns = time_ns
        self._frame_number = frame_number
        self._scenes = scenes if scenes else SceneCollection()
        self._active_scene = None
        self._game_objects = GameObjectCollection()
        self._pending_sibling_indices = []
        self._events = []
        self._states = {}
        # Every component by guid, to find it without its game object.
        self._components = {}
        self._assets = assets if assets else AssetCollection()
        self._xritk_interactions = (
            xritk_interactions
            if xritk_interactions
            else XRITKInteractionCollection()
        )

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
    def time_ns(self) -> int:
        return self._time_ns

    @property
    def time_s(self) -> float:
        return self._time_ns / 1e9

    def __repr__(self):
        return f"Frame(frame_number={self._frame_number}, scenes={[scene.name for scene in self._scenes]}, time_ns={self._time_ns})"
