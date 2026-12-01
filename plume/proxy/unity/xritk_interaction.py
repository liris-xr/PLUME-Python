from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from plume.proxy.unity.component import Component


class XRITKInteractionType(Enum):
    """Same values as the recorded XRITKInteractionType."""

    UNSPECIFIED = 0
    HOVER_ENTER = 1
    HOVER_EXIT = 2
    SELECT_ENTER = 3
    SELECT_EXIT = 4
    ACTIVATE_ENTER = 5
    ACTIVATE_EXIT = 6


@dataclass(frozen=True)
class XRITKInteraction:
    interactor: Component
    interactable: Component
    type: XRITKInteractionType
