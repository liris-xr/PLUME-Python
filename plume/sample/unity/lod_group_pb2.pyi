from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import vector3_pb2 as _vector3_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LODFadeMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LOD_FADE_MODE_NONE: _ClassVar[LODFadeMode]
    LOD_FADE_MODE_UNSPECIFIED: _ClassVar[LODFadeMode]
    LOD_FADE_MODE_CROSS_FADE: _ClassVar[LODFadeMode]
    LOD_FADE_MODE_SPEED_TREE: _ClassVar[LODFadeMode]
LOD_FADE_MODE_NONE: LODFadeMode
LOD_FADE_MODE_UNSPECIFIED: LODFadeMode
LOD_FADE_MODE_CROSS_FADE: LODFadeMode
LOD_FADE_MODE_SPEED_TREE: LODFadeMode

class LODGroupCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class LODGroupDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class LODGroupUpdate(_message.Message):
    __slots__ = ("component", "enabled", "local_reference_point", "size", "fade_mode", "animate_cross_fading", "lods")
    class LODs(_message.Message):
        __slots__ = ("lods",)
        LODS_FIELD_NUMBER: _ClassVar[int]
        lods: _containers.RepeatedCompositeFieldContainer[LOD]
        def __init__(self, lods: _Optional[_Iterable[_Union[LOD, _Mapping]]] = ...) -> None: ...
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    LOCAL_REFERENCE_POINT_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    FADE_MODE_FIELD_NUMBER: _ClassVar[int]
    ANIMATE_CROSS_FADING_FIELD_NUMBER: _ClassVar[int]
    LODS_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    local_reference_point: _vector3_pb2.Vector3
    size: float
    fade_mode: LODFadeMode
    animate_cross_fading: bool
    lods: LODGroupUpdate.LODs
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., local_reference_point: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., size: _Optional[float] = ..., fade_mode: _Optional[_Union[LODFadeMode, str]] = ..., animate_cross_fading: bool = ..., lods: _Optional[_Union[LODGroupUpdate.LODs, _Mapping]] = ...) -> None: ...

class LOD(_message.Message):
    __slots__ = ("screen_relative_transition_height", "fade_transition_width", "renderers")
    SCREEN_RELATIVE_TRANSITION_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    FADE_TRANSITION_WIDTH_FIELD_NUMBER: _ClassVar[int]
    RENDERERS_FIELD_NUMBER: _ClassVar[int]
    screen_relative_transition_height: float
    fade_transition_width: float
    renderers: _containers.RepeatedCompositeFieldContainer[_identifiers_pb2.ComponentIdentifier]
    def __init__(self, screen_relative_transition_height: _Optional[float] = ..., fade_transition_width: _Optional[float] = ..., renderers: _Optional[_Iterable[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]]] = ...) -> None: ...
