from __future__ import annotations

from plume.proxy.collection import Collection, to_uuid
from plume.proxy.unity.scene import Scene
from typing import Union, Optional
from uuid import UUID


class SceneCollection(Collection[Scene]):
    @staticmethod
    def _key(scene: Scene) -> int:
        return scene.runtime_id

    def with_runtime_id(self, runtime_id: int) -> Optional[Scene]:
        return self._items.get(runtime_id, None)

    def with_guid(self, guid: Union[str, UUID]) -> Optional[Scene]:
        """Returns the first loaded instance of the scene asset."""
        guid = to_uuid(guid)
        return self.first_or_default(lambda scene: scene.guid == guid)

    def first_with_name(self, name: str) -> Optional[Scene]:
        for scene in self:
            if scene.name == name:
                return scene
        return None

    def with_name(self, name: str) -> SceneCollection:
        return SceneCollection([scene for scene in self if scene.name == name])
