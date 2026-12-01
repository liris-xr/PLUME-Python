from __future__ import annotations

from typing import Optional, Sequence, Type, Union
from uuid import UUID

from plume.proxy.collection import GuidCollection
from plume.proxy.unity.component import Component
from plume.proxy.unity.game_object import GameObject


class GameObjectCollection(GuidCollection[GameObject]):
    def roots(self) -> GameObjectCollection:
        """The game objects without a parent."""
        return self.where(lambda g: g.transform.parent is None)

    def with_guids(
        self, guids: Sequence[Union[str, UUID]]
    ) -> GameObjectCollection:
        game_objects = (self.with_guid(guid) for guid in guids)
        return GameObjectCollection([g for g in game_objects if g is not None])

    def first_with_name(self, name: str) -> Optional[GameObject]:
        return self.first_or_default(lambda g: g.name == name)

    def with_name(self, name: str) -> GameObjectCollection:
        return self.where(lambda g: g.name == name)

    def with_names(self, names: Sequence[str]) -> GameObjectCollection:
        names = set(names)
        return self.where(lambda g: g.name in names)

    def with_tag(self, tag: str) -> GameObjectCollection:
        return self.where(lambda g: g.tag == tag)

    def with_layer(self, layer: int) -> GameObjectCollection:
        return self.where(lambda g: g.layer == layer)

    def with_component_type(
        self, component_type: Type[Component]
    ) -> GameObjectCollection:
        """The game objects with at least one component of the type."""
        return self.where(
            lambda g: g.components.first_with_type(component_type) is not None
        )
