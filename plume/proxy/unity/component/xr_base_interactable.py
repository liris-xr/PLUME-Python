from __future__ import annotations

from plume.proxy.unity.component import Component
from plume.proxy.unity.component.xr_base_interactor import XRBaseInteractor
from plume.proxy.unity.game_object import GameObject

from typing import Union
from uuid import UUID


class XRBaseInteractable(Component):
    _enabled: bool = True
    _hovering_interactors: tuple[XRBaseInteractor, ...] | None = None
    _selecting_interactors: tuple[XRBaseInteractor, ...] | None = None

    def __init__(
        self,
        guid: Union[str, UUID],
        game_object: GameObject,
        enabled: bool = True,
    ):
        super().__init__(guid, game_object)
        self._enabled = enabled

    @property
    def hovering_interactors(self) -> tuple[XRBaseInteractor, ...] | None:
        """The interactors hovering it, oldest first; None if not recorded."""
        return self._hovering_interactors

    @property
    def selecting_interactors(self) -> tuple[XRBaseInteractor, ...] | None:
        """The interactors selecting it, oldest first; None if not recorded."""
        return self._selecting_interactors
