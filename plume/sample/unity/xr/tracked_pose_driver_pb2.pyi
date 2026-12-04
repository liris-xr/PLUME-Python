from plume.sample.common import quaternion_pb2 as _quaternion_pb2
from plume.sample.common import vector3_pb2 as _vector3_pb2
from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class TrackingType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRACKING_TYPE_ROTATION_AND_POSITION: _ClassVar[TrackingType]
    TRACKING_TYPE_UNSPECIFIED: _ClassVar[TrackingType]
    TRACKING_TYPE_ROTATION_ONLY: _ClassVar[TrackingType]
    TRACKING_TYPE_POSITION_ONLY: _ClassVar[TrackingType]

class UpdateType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UPDATE_TYPE_UPDATE_AND_BEFORE_RENDER: _ClassVar[UpdateType]
    UPDATE_TYPE_UNSPECIFIED: _ClassVar[UpdateType]
    UPDATE_TYPE_UPDATE: _ClassVar[UpdateType]
    UPDATE_TYPE_BEFORE_RENDER: _ClassVar[UpdateType]
TRACKING_TYPE_ROTATION_AND_POSITION: TrackingType
TRACKING_TYPE_UNSPECIFIED: TrackingType
TRACKING_TYPE_ROTATION_ONLY: TrackingType
TRACKING_TYPE_POSITION_ONLY: TrackingType
UPDATE_TYPE_UPDATE_AND_BEFORE_RENDER: UpdateType
UPDATE_TYPE_UNSPECIFIED: UpdateType
UPDATE_TYPE_UPDATE: UpdateType
UPDATE_TYPE_BEFORE_RENDER: UpdateType

class TrackedPoseDriverCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class TrackedPoseDriverDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class TrackedPoseDriverUpdate(_message.Message):
    __slots__ = ("component", "enabled", "tracking_type", "update_type", "ignore_tracking_state", "position_input", "rotation_input")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    TRACKING_TYPE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_TYPE_FIELD_NUMBER: _ClassVar[int]
    IGNORE_TRACKING_STATE_FIELD_NUMBER: _ClassVar[int]
    POSITION_INPUT_FIELD_NUMBER: _ClassVar[int]
    ROTATION_INPUT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    tracking_type: TrackingType
    update_type: UpdateType
    ignore_tracking_state: bool
    position_input: InputBindingPaths
    rotation_input: InputBindingPaths
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., tracking_type: _Optional[_Union[TrackingType, str]] = ..., update_type: _Optional[_Union[UpdateType, str]] = ..., ignore_tracking_state: bool = ..., position_input: _Optional[_Union[InputBindingPaths, _Mapping]] = ..., rotation_input: _Optional[_Union[InputBindingPaths, _Mapping]] = ...) -> None: ...

class InputBindingPaths(_message.Message):
    __slots__ = ("paths",)
    PATHS_FIELD_NUMBER: _ClassVar[int]
    paths: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, paths: _Optional[_Iterable[str]] = ...) -> None: ...

class LegacyTrackedPoseDriverCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class LegacyTrackedPoseDriverDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class LegacyTrackedPoseDriverUpdate(_message.Message):
    __slots__ = ("component", "enabled", "use_relative_transform", "origin_position", "origin_rotation")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    USE_RELATIVE_TRANSFORM_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_POSITION_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_ROTATION_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    use_relative_transform: bool
    origin_position: _vector3_pb2.Vector3
    origin_rotation: _quaternion_pb2.Quaternion
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., use_relative_transform: bool = ..., origin_position: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., origin_rotation: _Optional[_Union[_quaternion_pb2.Quaternion, _Mapping]] = ...) -> None: ...
