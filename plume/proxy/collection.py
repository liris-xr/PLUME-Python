from __future__ import annotations

import functools
from abc import ABC
from typing import (
    Any,
    Dict,
    Generic,
    Hashable,
    Iterable,
    Optional,
    Sequence,
    TypeVar,
    Union,
)
from uuid import UUID

T = TypeVar("T")


def to_uuid(guid: Union[str, UUID]) -> Optional[UUID]:
    """Returns the guid as a UUID, or None if it is not a valid guid."""
    return guid if isinstance(guid, UUID) else _parse_uuid(guid)


# Records refer to the same objects again and again.
@functools.cache
def _parse_uuid(guid: str) -> Optional[UUID]:
    try:
        return UUID(guid)
    except ValueError:
        return None


class Collection(ABC, Generic[T], Iterable[T]):
    """An insertion-ordered set of items."""

    # Items by key: adding and removing take O(1).
    _items: Dict[Hashable, T]

    def __init__(self, items: Optional[Sequence[T]] = None):
        self._items = {}
        for item in items or []:
            self._items.setdefault(self._key(item), item)

    @staticmethod
    def _key(item: T) -> Any:
        """The key identifying an item in the collection.

        A key that is not the item itself (e.g. its guid) lets the collection
        be copied: a copied item can be incomplete while it is inserted.
        """
        return item

    def _add(self, item: T) -> bool:
        key = self._key(item)
        if key in self._items:
            return False
        self._items[key] = item
        return True

    def _remove(self, item: T) -> bool:
        if item is None:
            return False
        return self._items.pop(self._key(item), None) is not None

    def __len__(self) -> int:
        return len(self._items)

    def __getitem__(self, index: int) -> T:
        # shortcut: O(n), index the items in a list if this gets hot.
        return list(self._items.values())[index]

    def __iter__(self):
        return iter(self._items.values())

    def __contains__(self, item: T) -> bool:
        return item is not None and self._key(item) in self._items

    def __str__(self):
        return f"[{', '.join(str(item) for item in self)}]"

    def __repr__(self):
        return f"{type(self).__name__}(items={list(self)})"


class GuidCollection(Collection[T]):
    """A collection of objects identified by their guid."""

    @staticmethod
    def _key(item: T) -> UUID:
        return item.guid

    def with_guid(self, guid: Union[str, UUID]) -> Optional[T]:
        return self._items.get(to_uuid(guid))

    def _remove_by_guid(self, guid: Union[str, UUID]) -> bool:
        return self._remove(self.with_guid(guid))
