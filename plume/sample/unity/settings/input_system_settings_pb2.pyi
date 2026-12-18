from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class InputUpdateMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INPUT_UPDATE_MODE_UNSPECIFIED: _ClassVar[InputUpdateMode]
    INPUT_UPDATE_MODE_DYNAMIC_UPDATE: _ClassVar[InputUpdateMode]
    INPUT_UPDATE_MODE_FIXED_UPDATE: _ClassVar[InputUpdateMode]
    INPUT_UPDATE_MODE_MANUAL: _ClassVar[InputUpdateMode]

class InputBackgroundBehavior(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INPUT_BACKGROUND_BEHAVIOR_RESET_AND_DISABLE_NON_BACKGROUND_DEVICES: _ClassVar[InputBackgroundBehavior]
    INPUT_BACKGROUND_BEHAVIOR_RESET_AND_DISABLE_ALL_DEVICES: _ClassVar[InputBackgroundBehavior]
    INPUT_BACKGROUND_BEHAVIOR_IGNORE_FOCUS: _ClassVar[InputBackgroundBehavior]
INPUT_UPDATE_MODE_UNSPECIFIED: InputUpdateMode
INPUT_UPDATE_MODE_DYNAMIC_UPDATE: InputUpdateMode
INPUT_UPDATE_MODE_FIXED_UPDATE: InputUpdateMode
INPUT_UPDATE_MODE_MANUAL: InputUpdateMode
INPUT_BACKGROUND_BEHAVIOR_RESET_AND_DISABLE_NON_BACKGROUND_DEVICES: InputBackgroundBehavior
INPUT_BACKGROUND_BEHAVIOR_RESET_AND_DISABLE_ALL_DEVICES: InputBackgroundBehavior
INPUT_BACKGROUND_BEHAVIOR_IGNORE_FOCUS: InputBackgroundBehavior

class InputSystemSettingsUpdate(_message.Message):
    __slots__ = ("update_mode", "background_behavior", "polling_frequency")
    UPDATE_MODE_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_BEHAVIOR_FIELD_NUMBER: _ClassVar[int]
    POLLING_FREQUENCY_FIELD_NUMBER: _ClassVar[int]
    update_mode: InputUpdateMode
    background_behavior: InputBackgroundBehavior
    polling_frequency: float
    def __init__(self, update_mode: _Optional[_Union[InputUpdateMode, str]] = ..., background_behavior: _Optional[_Union[InputBackgroundBehavior, str]] = ..., polling_frequency: _Optional[float] = ...) -> None: ...
