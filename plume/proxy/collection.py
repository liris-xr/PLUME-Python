from __future__ import annotations

import functools
from abc import ABC
from typing import (
    Any,
    Generic,
    Hashable,
    TypeVar,
    Callable,
    Optional,
    Dict,
    Type,
    Sequence,
    Union,
    Iterable,
)

from uuid import UUID

C = TypeVar("C", bound="Collection")
T = TypeVar("T")
K = TypeVar("K")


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
    # Items by key, in insertion order: adding and removing take O(1).
    _items: Dict[Hashable, T]

    def __init__(self, items: Optional[Sequence[T]] = None):
        self._items = {}

        if items is not None:
            for item in items:
                self._items.setdefault(self._key(item), item)

        self.__post_init__()

    def __post_init__(self):
        pass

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

    def where(self: C, predicate: Callable[[T], bool]) -> C:
        return type(self)([item for item in self if predicate(item)])

    def first_or_default(
        self,
        predicate: Optional[Callable[[T], bool]] = None,
        default: Optional[T] = None,
    ) -> Optional[T]:
        for item in self:
            if predicate is None or predicate(item):
                return item
        return default

    def last_or_default(
        self,
        predicate: Optional[Callable[[T], bool]] = None,
        default: Optional[T] = None,
    ) -> Optional[T]:
        for item in reversed(self._items.values()):
            if predicate is None or predicate(item):
                return item
        return default

    def first(
        self, predicate: Optional[Callable[[T], bool]] = None
    ) -> Optional[T]:
        for item in self:
            if predicate is None or predicate(item):
                return item
        raise ValueError("Sequence contains no matching element")

    def last(self, predicate: Optional[Callable[[T], bool]]) -> Optional[T]:
        for item in reversed(self._items.values()):
            if predicate is None or predicate(item):
                return item
        raise ValueError("Sequence contains no matching element")

    def sort_by(self: C, key: Callable[[T], int], reverse: bool = False) -> C:
        return type(self)(sorted(self, key=key, reverse=reverse))

    def group_by(self: C, key: Callable[[T], K]) -> Dict[Type[K], C]:
        groups: Dict[K, C] = {}
        for item in self:
            key = key(item)
            if key in groups:
                groups[key]._add(item)
            else:
                groups[key] = type(self)([item])
        return groups

    def except_with(self: C, predicate: Callable[[T], bool]) -> C:
        return type(self)({item for item in self if not predicate(item)})

    def __or__(self, value):
        if isinstance(value, (list, set, tuple, Collection)):
            return type(self)(set(self) | set(value))
        else:
            return type(self)(set(self) | {value})

    def __and__(self, value):
        if isinstance(value, (list, set, tuple, Collection)):
            return type(self)(set(self) & set(value))
        else:
            return type(self)(set(self) & {value})

    def __sub__(self, value):
        if isinstance(value, (list, set, tuple, Collection)):
            return type(self)(set(self) - set(value))
        else:
            return type(self)(set(self) - {value})

    def __xor__(self, value):
        if isinstance(value, (list, set, tuple, Collection)):
            return type(self)(set(self) ^ set(value))
        else:
            return type(self)(set(self) ^ {value})

    def __eq__(self, value):
        if isinstance(value, Collection):
            return list(self) == list(value)
        else:
            return False

    def __str__(self):
        return f"[{', '.join(str(item) for item in self)}]"

    def __repr__(self):
        return f"{type(self).__name__}(items={list(self)})"
