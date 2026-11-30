from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import color_pb2 as _color_pb2
from plume.sample.common import vector4_pb2 as _vector4_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class VolumeCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class VolumeDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class VolumeUpdate(_message.Message):
    __slots__ = ("component", "is_global", "colliders", "blend_distance", "weight", "priority", "shared_profile", "enabled", "profile")
    class Colliders(_message.Message):
        __slots__ = ("ids",)
        IDS_FIELD_NUMBER: _ClassVar[int]
        ids: _containers.RepeatedCompositeFieldContainer[_identifiers_pb2.ComponentIdentifier]
        def __init__(self, ids: _Optional[_Iterable[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]]] = ...) -> None: ...
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    IS_GLOBAL_FIELD_NUMBER: _ClassVar[int]
    COLLIDERS_FIELD_NUMBER: _ClassVar[int]
    BLEND_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    WEIGHT_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    SHARED_PROFILE_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    is_global: bool
    colliders: VolumeUpdate.Colliders
    blend_distance: float
    weight: float
    priority: float
    shared_profile: _identifiers_pb2.AssetIdentifier
    enabled: bool
    profile: _identifiers_pb2.AssetIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., is_global: bool = ..., colliders: _Optional[_Union[VolumeUpdate.Colliders, _Mapping]] = ..., blend_distance: _Optional[float] = ..., weight: _Optional[float] = ..., priority: _Optional[float] = ..., shared_profile: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., enabled: bool = ..., profile: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ...) -> None: ...

class VolumeProfileCreate(_message.Message):
    __slots__ = ("profile", "source")
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    profile: _identifiers_pb2.AssetIdentifier
    source: _identifiers_pb2.AssetIdentifier
    def __init__(self, profile: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., source: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ...) -> None: ...

class VolumeProfileDestroy(_message.Message):
    __slots__ = ("profile",)
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    profile: _identifiers_pb2.AssetIdentifier
    def __init__(self, profile: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ...) -> None: ...

class VolumeComponentUpdate(_message.Message):
    __slots__ = ("profile", "type", "active", "parameters")
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    profile: _identifiers_pb2.AssetIdentifier
    type: str
    active: bool
    parameters: _containers.RepeatedCompositeFieldContainer[VolumeParameter]
    def __init__(self, profile: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., type: _Optional[str] = ..., active: bool = ..., parameters: _Optional[_Iterable[_Union[VolumeParameter, _Mapping]]] = ...) -> None: ...

class VolumeParameter(_message.Message):
    __slots__ = ("name", "override_state", "float_value", "int_value", "bool_value", "color_value", "vector_value", "object_value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    OVERRIDE_STATE_FIELD_NUMBER: _ClassVar[int]
    FLOAT_VALUE_FIELD_NUMBER: _ClassVar[int]
    INT_VALUE_FIELD_NUMBER: _ClassVar[int]
    BOOL_VALUE_FIELD_NUMBER: _ClassVar[int]
    COLOR_VALUE_FIELD_NUMBER: _ClassVar[int]
    VECTOR_VALUE_FIELD_NUMBER: _ClassVar[int]
    OBJECT_VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    override_state: bool
    float_value: float
    int_value: int
    bool_value: bool
    color_value: _color_pb2.Color
    vector_value: _vector4_pb2.Vector4
    object_value: _identifiers_pb2.AssetIdentifier
    def __init__(self, name: _Optional[str] = ..., override_state: bool = ..., float_value: _Optional[float] = ..., int_value: _Optional[int] = ..., bool_value: bool = ..., color_value: _Optional[_Union[_color_pb2.Color, _Mapping]] = ..., vector_value: _Optional[_Union[_vector4_pb2.Vector4, _Mapping]] = ..., object_value: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ...) -> None: ...
