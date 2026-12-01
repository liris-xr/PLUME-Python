from __future__ import annotations

from plume.proxy.collection import Collection
from plume.proxy.unity.scene import Scene
from typing import Union, Optional
from uuid import UUID


class SceneCollection(Collection[Scene]):
    _runtime_id_to_scene: dict[int, Scene]

    def __post_init__(self):
        self._runtime_id_to_scene = {scene.runtime_id: scene for scene in self}

    def _remove(self, scene: Scene) -> bool:
        if scene is None or not super()._remove(scene):
            return False
        del self._runtime_id_to_scene[scene.runtime_id]
        return True

    def _add(self, scene: Scene) -> bool:
        if scene.runtime_id in self._runtime_id_to_scene:
            return False
        if not super()._add(scene):
            return False
        self._runtime_id_to_scene[scene.runtime_id] = scene
        return True

    def with_runtime_id(self, runtime_id: int) -> Optional[Scene]:
        return self._runtime_id_to_scene.get(runtime_id, None)

    def with_guid(self, guid: Union[str, UUID]) -> Optional[Scene]:
        """Returns the first loaded instance of the scene asset."""
        try:
            guid = UUID(guid) if isinstance(guid, str) else guid
        except ValueError:
            return None
        return self.first_or_default(lambda scene: scene.guid == guid)

    def first_with_name(self, name: str) -> Optional[Scene]:
        for scene in self:
            if scene.name == name:
                return scene
        return None

    def with_name(self, name: str) -> SceneCollection:
        return SceneCollection([scene for scene in self if scene.name == name])
