from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import vector3_pb2 as _vector3_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ProbeMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROBE_MODE_BAKED: _ClassVar[ProbeMode]
    PROBE_MODE_UNSPECIFIED: _ClassVar[ProbeMode]
    PROBE_MODE_REALTIME: _ClassVar[ProbeMode]
    PROBE_MODE_CUSTOM: _ClassVar[ProbeMode]

class InfluenceShape(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INFLUENCE_SHAPE_BOX: _ClassVar[InfluenceShape]
    INFLUENCE_SHAPE_UNSPECIFIED: _ClassVar[InfluenceShape]
    INFLUENCE_SHAPE_SPHERE: _ClassVar[InfluenceShape]

class ProxyShape(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROXY_SHAPE_BOX: _ClassVar[ProxyShape]
    PROXY_SHAPE_UNSPECIFIED: _ClassVar[ProxyShape]
    PROXY_SHAPE_SPHERE: _ClassVar[ProxyShape]
    PROXY_SHAPE_INFINITE: _ClassVar[ProxyShape]
PROBE_MODE_BAKED: ProbeMode
PROBE_MODE_UNSPECIFIED: ProbeMode
PROBE_MODE_REALTIME: ProbeMode
PROBE_MODE_CUSTOM: ProbeMode
INFLUENCE_SHAPE_BOX: InfluenceShape
INFLUENCE_SHAPE_UNSPECIFIED: InfluenceShape
INFLUENCE_SHAPE_SPHERE: InfluenceShape
PROXY_SHAPE_BOX: ProxyShape
PROXY_SHAPE_UNSPECIFIED: ProxyShape
PROXY_SHAPE_SPHERE: ProxyShape
PROXY_SHAPE_INFINITE: ProxyShape

class HDAdditionalReflectionDataCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class HDAdditionalReflectionDataDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class HDAdditionalReflectionDataUpdate(_message.Message):
    __slots__ = ("component", "enabled", "mode", "baked_texture", "custom_texture", "multiplier", "weight", "fade_distance", "range_compression_factor", "light_layers", "proxy_volume", "influence_volume")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    BAKED_TEXTURE_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_TEXTURE_FIELD_NUMBER: _ClassVar[int]
    MULTIPLIER_FIELD_NUMBER: _ClassVar[int]
    WEIGHT_FIELD_NUMBER: _ClassVar[int]
    FADE_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    RANGE_COMPRESSION_FACTOR_FIELD_NUMBER: _ClassVar[int]
    LIGHT_LAYERS_FIELD_NUMBER: _ClassVar[int]
    PROXY_VOLUME_FIELD_NUMBER: _ClassVar[int]
    INFLUENCE_VOLUME_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    mode: ProbeMode
    baked_texture: _identifiers_pb2.AssetIdentifier
    custom_texture: _identifiers_pb2.AssetIdentifier
    multiplier: float
    weight: float
    fade_distance: float
    range_compression_factor: float
    light_layers: int
    proxy_volume: _identifiers_pb2.ComponentIdentifier
    influence_volume: InfluenceVolume
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., mode: _Optional[_Union[ProbeMode, str]] = ..., baked_texture: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., custom_texture: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., multiplier: _Optional[float] = ..., weight: _Optional[float] = ..., fade_distance: _Optional[float] = ..., range_compression_factor: _Optional[float] = ..., light_layers: _Optional[int] = ..., proxy_volume: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., influence_volume: _Optional[_Union[InfluenceVolume, _Mapping]] = ...) -> None: ...

class InfluenceVolume(_message.Message):
    __slots__ = ("shape", "box_size", "box_blend_distance_positive", "box_blend_distance_negative", "box_blend_normal_distance_positive", "box_blend_normal_distance_negative", "box_side_fade_positive", "box_side_fade_negative", "sphere_radius", "sphere_blend_distance", "sphere_blend_normal_distance")
    SHAPE_FIELD_NUMBER: _ClassVar[int]
    BOX_SIZE_FIELD_NUMBER: _ClassVar[int]
    BOX_BLEND_DISTANCE_POSITIVE_FIELD_NUMBER: _ClassVar[int]
    BOX_BLEND_DISTANCE_NEGATIVE_FIELD_NUMBER: _ClassVar[int]
    BOX_BLEND_NORMAL_DISTANCE_POSITIVE_FIELD_NUMBER: _ClassVar[int]
    BOX_BLEND_NORMAL_DISTANCE_NEGATIVE_FIELD_NUMBER: _ClassVar[int]
    BOX_SIDE_FADE_POSITIVE_FIELD_NUMBER: _ClassVar[int]
    BOX_SIDE_FADE_NEGATIVE_FIELD_NUMBER: _ClassVar[int]
    SPHERE_RADIUS_FIELD_NUMBER: _ClassVar[int]
    SPHERE_BLEND_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    SPHERE_BLEND_NORMAL_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    shape: InfluenceShape
    box_size: _vector3_pb2.Vector3
    box_blend_distance_positive: _vector3_pb2.Vector3
    box_blend_distance_negative: _vector3_pb2.Vector3
    box_blend_normal_distance_positive: _vector3_pb2.Vector3
    box_blend_normal_distance_negative: _vector3_pb2.Vector3
    box_side_fade_positive: _vector3_pb2.Vector3
    box_side_fade_negative: _vector3_pb2.Vector3
    sphere_radius: float
    sphere_blend_distance: float
    sphere_blend_normal_distance: float
    def __init__(self, shape: _Optional[_Union[InfluenceShape, str]] = ..., box_size: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., box_blend_distance_positive: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., box_blend_distance_negative: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., box_blend_normal_distance_positive: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., box_blend_normal_distance_negative: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., box_side_fade_positive: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., box_side_fade_negative: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., sphere_radius: _Optional[float] = ..., sphere_blend_distance: _Optional[float] = ..., sphere_blend_normal_distance: _Optional[float] = ...) -> None: ...

class ReflectionProxyVolumeCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class ReflectionProxyVolumeDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class ReflectionProxyVolumeUpdate(_message.Message):
    __slots__ = ("component", "enabled", "shape", "box_size", "sphere_radius")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    SHAPE_FIELD_NUMBER: _ClassVar[int]
    BOX_SIZE_FIELD_NUMBER: _ClassVar[int]
    SPHERE_RADIUS_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    shape: ProxyShape
    box_size: _vector3_pb2.Vector3
    sphere_radius: float
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., shape: _Optional[_Union[ProxyShape, str]] = ..., box_size: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., sphere_radius: _Optional[float] = ...) -> None: ...
