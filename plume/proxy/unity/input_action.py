from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union
from enum import Enum

from plume.sample.unity.input_action_pb2 import (
    InputActionType as InputActionTypeSample,
)

from plume.proxy.common.vector2 import Vector2
from plume.proxy.common.vector3 import Vector3
from plume.proxy.common.quaternion import Quaternion


class InputActionType(Enum):
    UNDEFINED = 0
    VALUE = 1
    BUTTON = 2
    PASSTHROUGH = 3

    @staticmethod
    def from_message(
        input_action_type: InputActionTypeSample,
    ) -> InputActionType:
        if input_action_type == InputActionTypeSample.INPUT_ACTION_TYPE_VALUE:
            return InputActionType.VALUE
        elif (
            input_action_type == InputActionTypeSample.INPUT_ACTION_TYPE_BUTTON
        ):
            return InputActionType.BUTTON
        elif (
            input_action_type
            == InputActionTypeSample.INPUT_ACTION_TYPE_PASSTHROUGH
        ):
            return InputActionType.PASSTHROUGH
        else:
            return InputActionType.UNDEFINED

    def __repr__(self):
        return self.name


# Same values as the recorded InputActionPhase.
class InputActionPhase(Enum):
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
