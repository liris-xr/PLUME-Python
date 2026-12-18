from plume.sample.common import vector3_pb2 as _vector3_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class StereoRenderingMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    STEREO_RENDERING_MODE_MULTI_PASS: _ClassVar[StereoRenderingMode]
    STEREO_RENDERING_MODE_UNSPECIFIED: _ClassVar[StereoRenderingMode]
    STEREO_RENDERING_MODE_SINGLE_PASS: _ClassVar[StereoRenderingMode]
    STEREO_RENDERING_MODE_SINGLE_PASS_INSTANCED: _ClassVar[StereoRenderingMode]
    STEREO_RENDERING_MODE_SINGLE_PASS_MULTIVIEW: _ClassVar[StereoRenderingMode]

class TrackingOriginMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRACKING_ORIGIN_MODE_UNKNOWN: _ClassVar[TrackingOriginMode]
    TRACKING_ORIGIN_MODE_DEVICE: _ClassVar[TrackingOriginMode]
    TRACKING_ORIGIN_MODE_FLOOR: _ClassVar[TrackingOriginMode]
    TRACKING_ORIGIN_MODE_TRACKING_REFERENCE: _ClassVar[TrackingOriginMode]
    TRACKING_ORIGIN_MODE_UNBOUNDED: _ClassVar[TrackingOriginMode]
STEREO_RENDERING_MODE_MULTI_PASS: StereoRenderingMode
STEREO_RENDERING_MODE_UNSPECIFIED: StereoRenderingMode
STEREO_RENDERING_MODE_SINGLE_PASS: StereoRenderingMode
STEREO_RENDERING_MODE_SINGLE_PASS_INSTANCED: StereoRenderingMode
STEREO_RENDERING_MODE_SINGLE_PASS_MULTIVIEW: StereoRenderingMode
TRACKING_ORIGIN_MODE_UNKNOWN: TrackingOriginMode
TRACKING_ORIGIN_MODE_DEVICE: TrackingOriginMode
TRACKING_ORIGIN_MODE_FLOOR: TrackingOriginMode
TRACKING_ORIGIN_MODE_TRACKING_REFERENCE: TrackingOriginMode
TRACKING_ORIGIN_MODE_UNBOUNDED: TrackingOriginMode

class XRSettingsUpdate(_message.Message):
    __slots__ = ("loader", "display_subsystem", "display_refresh_rate", "eye_texture_width", "eye_texture_height", "eye_texture_resolution_scale", "stereo_rendering_mode", "tracking_origin_mode", "tracking_origin_updates", "openxr_runtime_name", "openxr_runtime_version", "openxr_extensions", "boundary_points")
    LOADER_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_SUBSYSTEM_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_REFRESH_RATE_FIELD_NUMBER: _ClassVar[int]
    EYE_TEXTURE_WIDTH_FIELD_NUMBER: _ClassVar[int]
    EYE_TEXTURE_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    EYE_TEXTURE_RESOLUTION_SCALE_FIELD_NUMBER: _ClassVar[int]
    STEREO_RENDERING_MODE_FIELD_NUMBER: _ClassVar[int]
    TRACKING_ORIGIN_MODE_FIELD_NUMBER: _ClassVar[int]
    TRACKING_ORIGIN_UPDATES_FIELD_NUMBER: _ClassVar[int]
    OPENXR_RUNTIME_NAME_FIELD_NUMBER: _ClassVar[int]
    OPENXR_RUNTIME_VERSION_FIELD_NUMBER: _ClassVar[int]
    OPENXR_EXTENSIONS_FIELD_NUMBER: _ClassVar[int]
    BOUNDARY_POINTS_FIELD_NUMBER: _ClassVar[int]
    loader: str
    display_subsystem: str
    display_refresh_rate: float
    eye_texture_width: int
    eye_texture_height: int
    eye_texture_resolution_scale: float
    stereo_rendering_mode: StereoRenderingMode
    tracking_origin_mode: TrackingOriginMode
    tracking_origin_updates: int
    openxr_runtime_name: str
    openxr_runtime_version: str
    openxr_extensions: _containers.RepeatedScalarFieldContainer[str]
    boundary_points: _containers.RepeatedCompositeFieldContainer[_vector3_pb2.Vector3]
    def __init__(self, loader: _Optional[str] = ..., display_subsystem: _Optional[str] = ..., display_refresh_rate: _Optional[float] = ..., eye_texture_width: _Optional[int] = ..., eye_texture_height: _Optional[int] = ..., eye_texture_resolution_scale: _Optional[float] = ..., stereo_rendering_mode: _Optional[_Union[StereoRenderingMode, str]] = ..., tracking_origin_mode: _Optional[_Union[TrackingOriginMode, str]] = ..., tracking_origin_updates: _Optional[int] = ..., openxr_runtime_name: _Optional[str] = ..., openxr_runtime_version: _Optional[str] = ..., openxr_extensions: _Optional[_Iterable[str]] = ..., boundary_points: _Optional[_Iterable[_Union[_vector3_pb2.Vector3, _Mapping]]] = ...) -> None: ...
