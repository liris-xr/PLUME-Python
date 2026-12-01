from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import animation_curve_pb2 as _animation_curve_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LensFlareCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class LensFlareDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class LensFlareUpdate(_message.Message):
    __slots__ = ("component", "enabled", "lens_flare_data", "intensity", "scale", "max_attenuation_distance", "max_attenuation_scale", "distance_attenuation_curve", "scale_by_distance_curve", "attenuation_by_light_shape", "radial_screen_attenuation_curve", "use_occlusion", "occlusion_radius", "sample_count", "occlusion_offset", "allow_off_screen", "volumetric_cloud_occlusion")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    LENS_FLARE_DATA_FIELD_NUMBER: _ClassVar[int]
    INTENSITY_FIELD_NUMBER: _ClassVar[int]
    SCALE_FIELD_NUMBER: _ClassVar[int]
    MAX_ATTENUATION_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    MAX_ATTENUATION_SCALE_FIELD_NUMBER: _ClassVar[int]
    DISTANCE_ATTENUATION_CURVE_FIELD_NUMBER: _ClassVar[int]
    SCALE_BY_DISTANCE_CURVE_FIELD_NUMBER: _ClassVar[int]
    ATTENUATION_BY_LIGHT_SHAPE_FIELD_NUMBER: _ClassVar[int]
    RADIAL_SCREEN_ATTENUATION_CURVE_FIELD_NUMBER: _ClassVar[int]
    USE_OCCLUSION_FIELD_NUMBER: _ClassVar[int]
    OCCLUSION_RADIUS_FIELD_NUMBER: _ClassVar[int]
    SAMPLE_COUNT_FIELD_NUMBER: _ClassVar[int]
    OCCLUSION_OFFSET_FIELD_NUMBER: _ClassVar[int]
    ALLOW_OFF_SCREEN_FIELD_NUMBER: _ClassVar[int]
    VOLUMETRIC_CLOUD_OCCLUSION_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    lens_flare_data: _identifiers_pb2.AssetIdentifier
    intensity: float
    scale: float
    max_attenuation_distance: float
    max_attenuation_scale: float
    distance_attenuation_curve: _animation_curve_pb2.AnimationCurve
    scale_by_distance_curve: _animation_curve_pb2.AnimationCurve
    attenuation_by_light_shape: bool
    radial_screen_attenuation_curve: _animation_curve_pb2.AnimationCurve
    use_occlusion: bool
    occlusion_radius: float
    sample_count: int
    occlusion_offset: float
    allow_off_screen: bool
    volumetric_cloud_occlusion: bool
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., lens_flare_data: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., intensity: _Optional[float] = ..., scale: _Optional[float] = ..., max_attenuation_distance: _Optional[float] = ..., max_attenuation_scale: _Optional[float] = ..., distance_attenuation_curve: _Optional[_Union[_animation_curve_pb2.AnimationCurve, _Mapping]] = ..., scale_by_distance_curve: _Optional[_Union[_animation_curve_pb2.AnimationCurve, _Mapping]] = ..., attenuation_by_light_shape: bool = ..., radial_screen_attenuation_curve: _Optional[_Union[_animation_curve_pb2.AnimationCurve, _Mapping]] = ..., use_occlusion: bool = ..., occlusion_radius: _Optional[float] = ..., sample_count: _Optional[int] = ..., occlusion_offset: _Optional[float] = ..., allow_off_screen: bool = ..., volumetric_cloud_occlusion: bool = ...) -> None: ...
