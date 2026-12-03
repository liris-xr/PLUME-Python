from __future__ import annotations

from plume.proxy.collection import Collection
from plume.proxy.unity.scene import Scene


class SceneCollection(Collection[Scene]):
    @staticmethod
    def _key(scene: Scene) -> int:
        return scene.runtime_id

    def with_runtime_id(self, runtime_id: int) -> Scene | None:
        return self._items.get(runtime_id)
