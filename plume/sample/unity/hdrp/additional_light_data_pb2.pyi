from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import color_pb2 as _color_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class HDAdditionalLightDataCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class HDAdditionalLightDataDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class HDAdditionalLightDataUpdate(_message.Message):
    __slots__ = ("component", "enabled", "interacts_with_sky", "affect_diffuse", "affect_specular", "affects_volumetric", "light_dimmer", "volumetric_dimmer", "shadow_dimmer", "volumetric_shadow_dimmer", "volumetric_fade_distance", "shape_radius", "apply_range_attenuation", "surface_tint", "shadow_tint")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    INTERACTS_WITH_SKY_FIELD_NUMBER: _ClassVar[int]
    AFFECT_DIFFUSE_FIELD_NUMBER: _ClassVar[int]
    AFFECT_SPECULAR_FIELD_NUMBER: _ClassVar[int]
    AFFECTS_VOLUMETRIC_FIELD_NUMBER: _ClassVar[int]
    LIGHT_DIMMER_FIELD_NUMBER: _ClassVar[int]
    VOLUMETRIC_DIMMER_FIELD_NUMBER: _ClassVar[int]
    SHADOW_DIMMER_FIELD_NUMBER: _ClassVar[int]
    VOLUMETRIC_SHADOW_DIMMER_FIELD_NUMBER: _ClassVar[int]
    VOLUMETRIC_FADE_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    SHAPE_RADIUS_FIELD_NUMBER: _ClassVar[int]
    APPLY_RANGE_ATTENUATION_FIELD_NUMBER: _ClassVar[int]
    SURFACE_TINT_FIELD_NUMBER: _ClassVar[int]
    SHADOW_TINT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    interacts_with_sky: bool
    affect_diffuse: bool
    affect_specular: bool
    affects_volumetric: bool
    light_dimmer: float
    volumetric_dimmer: float
    shadow_dimmer: float
    volumetric_shadow_dimmer: float
    volumetric_fade_distance: float
    shape_radius: float
    apply_range_attenuation: bool
    surface_tint: _color_pb2.Color
    shadow_tint: _color_pb2.Color
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., interacts_with_sky: bool = ..., affect_diffuse: bool = ..., affect_specular: bool = ..., affects_volumetric: bool = ..., light_dimmer: _Optional[float] = ..., volumetric_dimmer: _Optional[float] = ..., shadow_dimmer: _Optional[float] = ..., volumetric_shadow_dimmer: _Optional[float] = ..., volumetric_fade_distance: _Optional[float] = ..., shape_radius: _Optional[float] = ..., apply_range_attenuation: bool = ..., surface_tint: _Optional[_Union[_color_pb2.Color, _Mapping]] = ..., shadow_tint: _Optional[_Union[_color_pb2.Color, _Mapping]] = ...) -> None: ...
