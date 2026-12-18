from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class FullScreenMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FULL_SCREEN_MODE_EXCLUSIVE_FULL_SCREEN: _ClassVar[FullScreenMode]
    FULL_SCREEN_MODE_UNSPECIFIED: _ClassVar[FullScreenMode]
    FULL_SCREEN_MODE_FULL_SCREEN_WINDOW: _ClassVar[FullScreenMode]
    FULL_SCREEN_MODE_MAXIMIZED_WINDOW: _ClassVar[FullScreenMode]
    FULL_SCREEN_MODE_WINDOWED: _ClassVar[FullScreenMode]
FULL_SCREEN_MODE_EXCLUSIVE_FULL_SCREEN: FullScreenMode
FULL_SCREEN_MODE_UNSPECIFIED: FullScreenMode
FULL_SCREEN_MODE_FULL_SCREEN_WINDOW: FullScreenMode
FULL_SCREEN_MODE_MAXIMIZED_WINDOW: FullScreenMode
FULL_SCREEN_MODE_WINDOWED: FullScreenMode

class ScreenUpdate(_message.Message):
    __slots__ = ("width", "height", "refresh_rate", "full_screen_mode", "window_width", "window_height")
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    REFRESH_RATE_FIELD_NUMBER: _ClassVar[int]
    FULL_SCREEN_MODE_FIELD_NUMBER: _ClassVar[int]
    WINDOW_WIDTH_FIELD_NUMBER: _ClassVar[int]
    WINDOW_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    width: int
    height: int
    refresh_rate: float
    full_screen_mode: FullScreenMode
    window_width: int
    window_height: int
    def __init__(self, width: _Optional[int] = ..., height: _Optional[int] = ..., refresh_rate: _Optional[float] = ..., full_screen_mode: _Optional[_Union[FullScreenMode, str]] = ..., window_width: _Optional[int] = ..., window_height: _Optional[int] = ...) -> None: ...
