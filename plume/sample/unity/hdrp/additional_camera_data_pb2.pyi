from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import color_pb2 as _color_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class HDClearColorMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HD_CLEAR_COLOR_MODE_SKY: _ClassVar[HDClearColorMode]
    HD_CLEAR_COLOR_MODE_UNSPECIFIED: _ClassVar[HDClearColorMode]
    HD_CLEAR_COLOR_MODE_COLOR: _ClassVar[HDClearColorMode]
    HD_CLEAR_COLOR_MODE_NONE: _ClassVar[HDClearColorMode]

class HDCameraAntialiasingMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HD_CAMERA_ANTIALIASING_MODE_NONE: _ClassVar[HDCameraAntialiasingMode]
    HD_CAMERA_ANTIALIASING_MODE_UNSPECIFIED: _ClassVar[HDCameraAntialiasingMode]
    HD_CAMERA_ANTIALIASING_MODE_FAST_APPROXIMATE: _ClassVar[HDCameraAntialiasingMode]
    HD_CAMERA_ANTIALIASING_MODE_TEMPORAL: _ClassVar[HDCameraAntialiasingMode]
    HD_CAMERA_ANTIALIASING_MODE_SUBPIXEL_MORPHOLOGICAL: _ClassVar[HDCameraAntialiasingMode]

class HDSMAAQualityLevel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HDSMAA_QUALITY_LEVEL_LOW: _ClassVar[HDSMAAQualityLevel]
    HDSMAA_QUALITY_LEVEL_UNSPECIFIED: _ClassVar[HDSMAAQualityLevel]
    HDSMAA_QUALITY_LEVEL_MEDIUM: _ClassVar[HDSMAAQualityLevel]
    HDSMAA_QUALITY_LEVEL_HIGH: _ClassVar[HDSMAAQualityLevel]

class HDTAAQualityLevel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HDTAA_QUALITY_LEVEL_LOW: _ClassVar[HDTAAQualityLevel]
    HDTAA_QUALITY_LEVEL_UNSPECIFIED: _ClassVar[HDTAAQualityLevel]
    HDTAA_QUALITY_LEVEL_MEDIUM: _ClassVar[HDTAAQualityLevel]
    HDTAA_QUALITY_LEVEL_HIGH: _ClassVar[HDTAAQualityLevel]
HD_CLEAR_COLOR_MODE_SKY: HDClearColorMode
HD_CLEAR_COLOR_MODE_UNSPECIFIED: HDClearColorMode
HD_CLEAR_COLOR_MODE_COLOR: HDClearColorMode
HD_CLEAR_COLOR_MODE_NONE: HDClearColorMode
HD_CAMERA_ANTIALIASING_MODE_NONE: HDCameraAntialiasingMode
HD_CAMERA_ANTIALIASING_MODE_UNSPECIFIED: HDCameraAntialiasingMode
HD_CAMERA_ANTIALIASING_MODE_FAST_APPROXIMATE: HDCameraAntialiasingMode
HD_CAMERA_ANTIALIASING_MODE_TEMPORAL: HDCameraAntialiasingMode
HD_CAMERA_ANTIALIASING_MODE_SUBPIXEL_MORPHOLOGICAL: HDCameraAntialiasingMode
HDSMAA_QUALITY_LEVEL_LOW: HDSMAAQualityLevel
HDSMAA_QUALITY_LEVEL_UNSPECIFIED: HDSMAAQualityLevel
HDSMAA_QUALITY_LEVEL_MEDIUM: HDSMAAQualityLevel
HDSMAA_QUALITY_LEVEL_HIGH: HDSMAAQualityLevel
HDTAA_QUALITY_LEVEL_LOW: HDTAAQualityLevel
HDTAA_QUALITY_LEVEL_UNSPECIFIED: HDTAAQualityLevel
HDTAA_QUALITY_LEVEL_MEDIUM: HDTAAQualityLevel
HDTAA_QUALITY_LEVEL_HIGH: HDTAAQualityLevel

class HDAdditionalCameraDataCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class HDAdditionalCameraDataDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class HDAdditionalCameraDataUpdate(_message.Message):
    __slots__ = ("component", "enabled", "clear_color_mode", "background_color_hdr", "clear_depth", "volume_layer_mask", "volume_anchor_override", "antialiasing", "smaa_quality", "taa_quality", "dithering", "stop_nans", "custom_rendering_settings", "xr_rendering", "focus_distance", "iso", "shutter_speed", "aperture", "frame_settings")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    CLEAR_COLOR_MODE_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_COLOR_HDR_FIELD_NUMBER: _ClassVar[int]
    CLEAR_DEPTH_FIELD_NUMBER: _ClassVar[int]
    VOLUME_LAYER_MASK_FIELD_NUMBER: _ClassVar[int]
    VOLUME_ANCHOR_OVERRIDE_FIELD_NUMBER: _ClassVar[int]
    ANTIALIASING_FIELD_NUMBER: _ClassVar[int]
    SMAA_QUALITY_FIELD_NUMBER: _ClassVar[int]
    TAA_QUALITY_FIELD_NUMBER: _ClassVar[int]
    DITHERING_FIELD_NUMBER: _ClassVar[int]
    STOP_NANS_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_RENDERING_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    XR_RENDERING_FIELD_NUMBER: _ClassVar[int]
    FOCUS_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    ISO_FIELD_NUMBER: _ClassVar[int]
    SHUTTER_SPEED_FIELD_NUMBER: _ClassVar[int]
    APERTURE_FIELD_NUMBER: _ClassVar[int]
    FRAME_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    clear_color_mode: HDClearColorMode
    background_color_hdr: _color_pb2.Color
    clear_depth: bool
    volume_layer_mask: int
    volume_anchor_override: _identifiers_pb2.ComponentIdentifier
    antialiasing: HDCameraAntialiasingMode
    smaa_quality: HDSMAAQualityLevel
    taa_quality: HDTAAQualityLevel
    dithering: bool
    stop_nans: bool
    custom_rendering_settings: bool
    xr_rendering: bool
    focus_distance: float
    iso: int
    shutter_speed: float
    aperture: float
    frame_settings: HDFrameSettings
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., clear_color_mode: _Optional[_Union[HDClearColorMode, str]] = ..., background_color_hdr: _Optional[_Union[_color_pb2.Color, _Mapping]] = ..., clear_depth: bool = ..., volume_layer_mask: _Optional[int] = ..., volume_anchor_override: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., antialiasing: _Optional[_Union[HDCameraAntialiasingMode, str]] = ..., smaa_quality: _Optional[_Union[HDSMAAQualityLevel, str]] = ..., taa_quality: _Optional[_Union[HDTAAQualityLevel, str]] = ..., dithering: bool = ..., stop_nans: bool = ..., custom_rendering_settings: bool = ..., xr_rendering: bool = ..., focus_distance: _Optional[float] = ..., iso: _Optional[int] = ..., shutter_speed: _Optional[float] = ..., aperture: _Optional[float] = ..., frame_settings: _Optional[_Union[HDFrameSettings, _Mapping]] = ...) -> None: ...

class HDFrameSettings(_message.Message):
    __slots__ = ("enabled_low", "enabled_high")
    ENABLED_LOW_FIELD_NUMBER: _ClassVar[int]
    ENABLED_HIGH_FIELD_NUMBER: _ClassVar[int]
    enabled_low: int
    enabled_high: int
    def __init__(self, enabled_low: _Optional[int] = ..., enabled_high: _Optional[int] = ...) -> None: ...
