from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RequestedTrackingOriginMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REQUESTED_TRACKING_ORIGIN_MODE_NOT_SPECIFIED: _ClassVar[RequestedTrackingOriginMode]
    REQUESTED_TRACKING_ORIGIN_MODE_UNSPECIFIED: _ClassVar[RequestedTrackingOriginMode]
    REQUESTED_TRACKING_ORIGIN_MODE_DEVICE: _ClassVar[RequestedTrackingOriginMode]
    REQUESTED_TRACKING_ORIGIN_MODE_FLOOR: _ClassVar[RequestedTrackingOriginMode]
REQUESTED_TRACKING_ORIGIN_MODE_NOT_SPECIFIED: RequestedTrackingOriginMode
REQUESTED_TRACKING_ORIGIN_MODE_UNSPECIFIED: RequestedTrackingOriginMode
REQUESTED_TRACKING_ORIGIN_MODE_DEVICE: RequestedTrackingOriginMode
REQUESTED_TRACKING_ORIGIN_MODE_FLOOR: RequestedTrackingOriginMode

class XROriginCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class XROriginDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class XROriginUpdate(_message.Message):
    __slots__ = ("component", "enabled", "camera", "camera_floor_offset_object", "requested_tracking_origin_mode", "camera_y_offset")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    CAMERA_FIELD_NUMBER: _ClassVar[int]
    CAMERA_FLOOR_OFFSET_OBJECT_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_TRACKING_ORIGIN_MODE_FIELD_NUMBER: _ClassVar[int]
    CAMERA_Y_OFFSET_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    camera: _identifiers_pb2.ComponentIdentifier
    camera_floor_offset_object: _identifiers_pb2.GameObjectIdentifier
    requested_tracking_origin_mode: RequestedTrackingOriginMode
    camera_y_offset: float
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., camera: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., camera_floor_offset_object: _Optional[_Union[_identifiers_pb2.GameObjectIdentifier, _Mapping]] = ..., requested_tracking_origin_mode: _Optional[_Union[RequestedTrackingOriginMode, str]] = ..., camera_y_offset: _Optional[float] = ...) -> None: ...
