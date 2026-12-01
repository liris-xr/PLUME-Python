from __future__ import annotations

from typing import Optional

from plume.proxy.collection import Collection
from plume.proxy.unity.scene import Scene


class SceneCollection(Collection[Scene]):
    @staticmethod
    def _key(scene: Scene) -> int:
        return scene.runtime_id

    def with_runtime_id(self, runtime_id: int) -> Optional[Scene]:
        return self._items.get(runtime_id)
