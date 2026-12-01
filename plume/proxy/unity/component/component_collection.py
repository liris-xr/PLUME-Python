from __future__ import annotations

from typing import TYPE_CHECKING, Optional, Type, TypeVar

from plume.proxy.collection import GuidCollection
from plume.proxy.unity.component.component import Component

if TYPE_CHECKING:
    from plume.proxy.unity.game_object import GameObject

TC = TypeVar("TC", bound=Component)


class ComponentCollection(GuidCollection[TC]):
    def first_with_type(self, component_type: Type[TC]) -> Optional[TC]:
        return self.first_or_default(lambda c: isinstance(c, component_type))

    def with_type(self, component_type: Type[TC]) -> ComponentCollection[TC]:
        return self.where(lambda c: isinstance(c, component_type))

    def with_type_name(self, type_name: str) -> ComponentCollection[TC]:
        """The components recorded with the given type, e.g. "Light"."""
        return self.where(lambda c: type_name in c.type_names)

    def with_game_object(
        self, game_object: GameObject
    ) -> ComponentCollection[TC]:
        return self.where(lambda c: c.game_object.guid == game_object.guid)
