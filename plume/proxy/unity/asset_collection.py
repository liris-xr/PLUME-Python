from __future__ import annotations
from typing import Union, Optional

from plume.proxy.collection import Collection, to_uuid
from plume.proxy.unity.asset import Asset

from uuid import UUID


class AssetCollection(Collection[Asset]):
    @staticmethod
    def _key(asset: Asset) -> UUID:
        return asset.guid

    def _remove_by_guid(self, guid: Union[str, UUID]) -> bool:
        return self._remove(self.with_guid(guid))

    def with_guid(self, guid: Union[str, UUID]) -> Optional[Asset]:
        guid = to_uuid(guid)
        return self._items.get(guid, None)
