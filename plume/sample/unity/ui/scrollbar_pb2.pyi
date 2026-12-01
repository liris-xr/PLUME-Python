from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ScrollbarDirection(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SCROLLBAR_DIRECTION_LEFT_TO_RIGHT: _ClassVar[ScrollbarDirection]
    SCROLLBAR_DIRECTION_RIGHT_TO_LEFT: _ClassVar[ScrollbarDirection]
    SCROLLBAR_DIRECTION_BOTTOM_TO_TOP: _ClassVar[ScrollbarDirection]
    SCROLLBAR_DIRECTION_TOP_TO_BOTTOM: _ClassVar[ScrollbarDirection]
SCROLLBAR_DIRECTION_LEFT_TO_RIGHT: ScrollbarDirection
SCROLLBAR_DIRECTION_RIGHT_TO_LEFT: ScrollbarDirection
SCROLLBAR_DIRECTION_BOTTOM_TO_TOP: ScrollbarDirection
SCROLLBAR_DIRECTION_TOP_TO_BOTTOM: ScrollbarDirection

class ScrollbarCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class ScrollbarDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class ScrollbarUpdate(_message.Message):
    __slots__ = ("component", "value", "size", "number_of_steps", "direction")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    NUMBER_OF_STEPS_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    value: float
    size: float
    number_of_steps: int
    direction: ScrollbarDirection
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., value: _Optional[float] = ..., size: _Optional[float] = ..., number_of_steps: _Optional[int] = ..., direction: _Optional[_Union[ScrollbarDirection, str]] = ...) -> None: ...
