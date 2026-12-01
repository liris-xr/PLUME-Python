from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import color_pb2 as _color_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class InputFieldCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class InputFieldDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class InputFieldUpdate(_message.Message):
    __slots__ = ("component", "text", "is_focused", "caret_position", "selection_anchor_position", "caret_color", "selection_color", "caret_width", "text_component", "caret_blink_rate")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    IS_FOCUSED_FIELD_NUMBER: _ClassVar[int]
    CARET_POSITION_FIELD_NUMBER: _ClassVar[int]
    SELECTION_ANCHOR_POSITION_FIELD_NUMBER: _ClassVar[int]
    CARET_COLOR_FIELD_NUMBER: _ClassVar[int]
    SELECTION_COLOR_FIELD_NUMBER: _ClassVar[int]
    CARET_WIDTH_FIELD_NUMBER: _ClassVar[int]
    TEXT_COMPONENT_FIELD_NUMBER: _ClassVar[int]
    CARET_BLINK_RATE_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    text: str
    is_focused: bool
    caret_position: int
    selection_anchor_position: int
    caret_color: _color_pb2.Color
    selection_color: _color_pb2.Color
    caret_width: int
    text_component: _identifiers_pb2.ComponentIdentifier
    caret_blink_rate: float
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., text: _Optional[str] = ..., is_focused: bool = ..., caret_position: _Optional[int] = ..., selection_anchor_position: _Optional[int] = ..., caret_color: _Optional[_Union[_color_pb2.Color, _Mapping]] = ..., selection_color: _Optional[_Union[_color_pb2.Color, _Mapping]] = ..., caret_width: _Optional[int] = ..., text_component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., caret_blink_rate: _Optional[float] = ...) -> None: ...

class InputFieldEndEdit(_message.Message):
    __slots__ = ("component", "text")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    text: str
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., text: _Optional[str] = ...) -> None: ...
