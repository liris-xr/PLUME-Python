from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import color_pb2 as _color_pb2
from plume.sample.common import vector2_pb2 as _vector2_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ShadowCreate(_message.Message):
    __slots__ = ("component", "outline")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    OUTLINE_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    outline: bool
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., outline: bool = ...) -> None: ...

class ShadowDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class ShadowUpdate(_message.Message):
    __slots__ = ("component", "enabled", "effect_color", "effect_distance", "use_graphic_alpha")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    EFFECT_COLOR_FIELD_NUMBER: _ClassVar[int]
    EFFECT_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    USE_GRAPHIC_ALPHA_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    effect_color: _color_pb2.Color
    effect_distance: _vector2_pb2.Vector2
    use_graphic_alpha: bool
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., effect_color: _Optional[_Union[_color_pb2.Color, _Mapping]] = ..., effect_distance: _Optional[_Union[_vector2_pb2.Vector2, _Mapping]] = ..., use_graphic_alpha: bool = ...) -> None: ...
