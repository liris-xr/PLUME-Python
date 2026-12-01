from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import vector2_pb2 as _vector2_pb2
from plume.sample.common import vector3_pb2 as _vector3_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DecalScaleMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DECAL_SCALE_MODE_SCALE_INVARIANT: _ClassVar[DecalScaleMode]
    DECAL_SCALE_MODE_UNSPECIFIED: _ClassVar[DecalScaleMode]
    DECAL_SCALE_MODE_INHERIT_FROM_HIERARCHY: _ClassVar[DecalScaleMode]
DECAL_SCALE_MODE_SCALE_INVARIANT: DecalScaleMode
DECAL_SCALE_MODE_UNSPECIFIED: DecalScaleMode
DECAL_SCALE_MODE_INHERIT_FROM_HIERARCHY: DecalScaleMode

class DecalProjectorCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class DecalProjectorDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class DecalProjectorUpdate(_message.Message):
    __slots__ = ("component", "enabled", "material", "size", "pivot", "uv_scale", "uv_bias", "fade_factor", "draw_distance", "fade_scale", "start_angle_fade", "end_angle_fade", "decal_layer_mask", "scale_mode", "affects_transparency")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    PIVOT_FIELD_NUMBER: _ClassVar[int]
    UV_SCALE_FIELD_NUMBER: _ClassVar[int]
    UV_BIAS_FIELD_NUMBER: _ClassVar[int]
    FADE_FACTOR_FIELD_NUMBER: _ClassVar[int]
    DRAW_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    FADE_SCALE_FIELD_NUMBER: _ClassVar[int]
    START_ANGLE_FADE_FIELD_NUMBER: _ClassVar[int]
    END_ANGLE_FADE_FIELD_NUMBER: _ClassVar[int]
    DECAL_LAYER_MASK_FIELD_NUMBER: _ClassVar[int]
    SCALE_MODE_FIELD_NUMBER: _ClassVar[int]
    AFFECTS_TRANSPARENCY_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    material: _identifiers_pb2.AssetIdentifier
    size: _vector3_pb2.Vector3
    pivot: _vector3_pb2.Vector3
    uv_scale: _vector2_pb2.Vector2
    uv_bias: _vector2_pb2.Vector2
    fade_factor: float
    draw_distance: float
    fade_scale: float
    start_angle_fade: float
    end_angle_fade: float
    decal_layer_mask: int
    scale_mode: DecalScaleMode
    affects_transparency: bool
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., material: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., size: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., pivot: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., uv_scale: _Optional[_Union[_vector2_pb2.Vector2, _Mapping]] = ..., uv_bias: _Optional[_Union[_vector2_pb2.Vector2, _Mapping]] = ..., fade_factor: _Optional[float] = ..., draw_distance: _Optional[float] = ..., fade_scale: _Optional[float] = ..., start_angle_fade: _Optional[float] = ..., end_angle_fade: _Optional[float] = ..., decal_layer_mask: _Optional[int] = ..., scale_mode: _Optional[_Union[DecalScaleMode, str]] = ..., affects_transparency: bool = ...) -> None: ...
