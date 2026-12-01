from __future__ import annotations

from typing import Optional, Union
from uuid import UUID

from plume.proxy.collection import Collection, to_uuid
from plume.proxy.unity.scene import Scene


class SceneCollection(Collection[Scene]):
    @staticmethod
    def _key(scene: Scene) -> int:
        return scene.runtime_id

    def with_runtime_id(self, runtime_id: int) -> Optional[Scene]:
        return self._items.get(runtime_id)

    def with_guid(self, guid: Union[str, UUID]) -> Optional[Scene]:
        """Returns the first loaded instance of the scene asset."""
        guid = to_uuid(guid)
        return self.first_or_default(lambda scene: scene.guid == guid)

    def first_with_name(self, name: str) -> Optional[Scene]:
        return self.first_or_default(lambda scene: scene.name == name)

    def with_name(self, name: str) -> SceneCollection:
        return self.where(lambda scene: scene.name == name)
