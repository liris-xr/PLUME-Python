from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from enum import Enum


from plume.proxy.common.vector2 import Vector2
from plume.proxy.common.vector3 import Vector3
from plume.proxy.common.quaternion import Quaternion


class InputActionType(Enum):
    """Same values as the recorded InputActionType."""

    UNDEFINED = -1
    VALUE = 0
    BUTTON = 1
    PASSTHROUGH = 2

    def __repr__(self):
        return self.name


class InputActionPhase(Enum):
    """Same values as the recorded InputActionPhase."""

    UNSPECIFIED = 0
    STARTED = 1
    PERFORMED = 2
    CANCELED = 3

    def __repr__(self):
        return self.name


@dataclass(frozen=True)
class InputAction:
    time_ns: int
    # "Map/Action", or "Action" for an action outside a map
    name: str
    binding_paths: List[str]
    type: InputActionType
    phase: InputActionPhase
    # Raw values (types without a dedicated field, e.g. an XR pose) are dicts
    # of their fields.
    value: Union[
        int, bool, float, Vector2, Vector3, Quaternion, Dict[str, Any], None
    ]
    # Set for a button action. Without interactions, it is pressed from
    # PERFORMED until the next STARTED or CANCELED.
    press_point: Optional[float] = None

    @property
    def time_s(self) -> float:
        return self.time_ns / 1e9
