from __future__ import annotations

from typing import TYPE_CHECKING, List
from uuid import UUID

from plume.proxy.unity.game_object_collection import GameObjectCollection

if TYPE_CHECKING:
    from plume.proxy.unity.component.transform import Transform


class Scene:
    """A loaded scene.

    The same scene asset (guid) loaded twice gives two scenes with different
    runtime ids.
    """

    _guid: UUID
    _name: str
    _asset_bundle_path: str
    _runtime_id: int
    _game_objects: GameObjectCollection
    # Root transforms in their order in the scene.
    _roots: List[Transform]

    def __init__(
        self, guid: UUID, name: str, asset_bundle_path: str, runtime_id: int
    ):
        self._guid = guid
        self._name = name
        self._asset_bundle_path = asset_bundle_path
        self._runtime_id = runtime_id
        self._game_objects = GameObjectCollection()
        self._roots = []

    @property
    def guid(self) -> UUID:
        return self._guid

    @property
    def name(self) -> str:
        return self._name

    @property
    def asset_bundle_path(self) -> str:
        return self._asset_bundle_path

    @property
    def runtime_id(self) -> int:
        return self._runtime_id

    @property
    def game_objects(self) -> GameObjectCollection:
        return self._game_objects

    def __repr__(self) -> str:
        return (
            f"Scene(guid={self._guid}, name={self._name}, "
            f"runtime_id={self._runtime_id}, "
            f"n_game_objects={len(self._game_objects)})"
        )
