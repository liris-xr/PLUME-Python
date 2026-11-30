from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SliderDirection(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SLIDER_DIRECTION_LEFT_TO_RIGHT: _ClassVar[SliderDirection]
    SLIDER_DIRECTION_RIGHT_TO_LEFT: _ClassVar[SliderDirection]
    SLIDER_DIRECTION_BOTTOM_TO_TOP: _ClassVar[SliderDirection]
    SLIDER_DIRECTION_TOP_TO_BOTTOM: _ClassVar[SliderDirection]
SLIDER_DIRECTION_LEFT_TO_RIGHT: SliderDirection
SLIDER_DIRECTION_RIGHT_TO_LEFT: SliderDirection
SLIDER_DIRECTION_BOTTOM_TO_TOP: SliderDirection
SLIDER_DIRECTION_TOP_TO_BOTTOM: SliderDirection

class SliderCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class SliderDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class SliderUpdate(_message.Message):
    __slots__ = ("component", "value", "min_value", "max_value", "whole_numbers", "direction")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    MIN_VALUE_FIELD_NUMBER: _ClassVar[int]
    MAX_VALUE_FIELD_NUMBER: _ClassVar[int]
    WHOLE_NUMBERS_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    value: float
    min_value: float
    max_value: float
    whole_numbers: bool
    direction: SliderDirection
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., value: _Optional[float] = ..., min_value: _Optional[float] = ..., max_value: _Optional[float] = ..., whole_numbers: bool = ..., direction: _Optional[_Union[SliderDirection, str]] = ...) -> None: ...
