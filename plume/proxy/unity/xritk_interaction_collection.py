from __future__ import annotations

from plume.proxy.collection import Collection
from plume.proxy.unity.component import Component
from plume.proxy.unity.xritk_interaction import (
    XRITKInteraction,
    XRITKInteractionType,
)


class XRITKInteractionCollection(Collection[XRITKInteraction]):
    def with_type(
        self, type: XRITKInteractionType
    ) -> XRITKInteractionCollection:
        return self.where(lambda i: i.type == type)

    def with_interactor(
        self, interactor: Component
    ) -> XRITKInteractionCollection:
        return self.where(lambda i: i.interactor.guid == interactor.guid)

    def with_interactable(
        self, interactable: Component
    ) -> XRITKInteractionCollection:
        return self.where(lambda i: i.interactable.guid == interactable.guid)
