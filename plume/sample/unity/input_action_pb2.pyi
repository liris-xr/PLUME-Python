from plume.sample.common import vector2_pb2 as _vector2_pb2
from plume.sample.common import vector3_pb2 as _vector3_pb2
from plume.sample.common import quaternion_pb2 as _quaternion_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ControlSpace(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONTROL_SPACE_UNKNOWN: _ClassVar[ControlSpace]
    CONTROL_SPACE_TRACKING: _ClassVar[ControlSpace]

class ScalarType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SCALAR_TYPE_UNSPECIFIED: _ClassVar[ScalarType]
    SCALAR_TYPE_BOOL: _ClassVar[ScalarType]
    SCALAR_TYPE_INT8: _ClassVar[ScalarType]
    SCALAR_TYPE_UINT8: _ClassVar[ScalarType]
    SCALAR_TYPE_INT16: _ClassVar[ScalarType]
    SCALAR_TYPE_UINT16: _ClassVar[ScalarType]
    SCALAR_TYPE_INT32: _ClassVar[ScalarType]
    SCALAR_TYPE_UINT32: _ClassVar[ScalarType]
    SCALAR_TYPE_INT64: _ClassVar[ScalarType]
    SCALAR_TYPE_UINT64: _ClassVar[ScalarType]
    SCALAR_TYPE_FLOAT32: _ClassVar[ScalarType]
    SCALAR_TYPE_FLOAT64: _ClassVar[ScalarType]
    SCALAR_TYPE_CHAR16: _ClassVar[ScalarType]

class InputActionPhase(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INPUT_ACTION_PHASE_UNSPECIFIED: _ClassVar[InputActionPhase]
    INPUT_ACTION_PHASE_STARTED: _ClassVar[InputActionPhase]
    INPUT_ACTION_PHASE_PERFORMED: _ClassVar[InputActionPhase]
    INPUT_ACTION_PHASE_CANCELED: _ClassVar[InputActionPhase]

class InputActionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INPUT_ACTION_TYPE_VALUE: _ClassVar[InputActionType]
    INPUT_ACTION_TYPE_UNSPECIFIED: _ClassVar[InputActionType]
    INPUT_ACTION_TYPE_BUTTON: _ClassVar[InputActionType]
    INPUT_ACTION_TYPE_PASSTHROUGH: _ClassVar[InputActionType]
CONTROL_SPACE_UNKNOWN: ControlSpace
CONTROL_SPACE_TRACKING: ControlSpace
SCALAR_TYPE_UNSPECIFIED: ScalarType
SCALAR_TYPE_BOOL: ScalarType
SCALAR_TYPE_INT8: ScalarType
SCALAR_TYPE_UINT8: ScalarType
SCALAR_TYPE_INT16: ScalarType
SCALAR_TYPE_UINT16: ScalarType
SCALAR_TYPE_INT32: ScalarType
SCALAR_TYPE_UINT32: ScalarType
SCALAR_TYPE_INT64: ScalarType
SCALAR_TYPE_UINT64: ScalarType
SCALAR_TYPE_FLOAT32: ScalarType
SCALAR_TYPE_FLOAT64: ScalarType
SCALAR_TYPE_CHAR16: ScalarType
INPUT_ACTION_PHASE_UNSPECIFIED: InputActionPhase
INPUT_ACTION_PHASE_STARTED: InputActionPhase
INPUT_ACTION_PHASE_PERFORMED: InputActionPhase
INPUT_ACTION_PHASE_CANCELED: InputActionPhase
INPUT_ACTION_TYPE_VALUE: InputActionType
INPUT_ACTION_TYPE_UNSPECIFIED: InputActionType
INPUT_ACTION_TYPE_BUTTON: InputActionType
INPUT_ACTION_TYPE_PASSTHROUGH: InputActionType

class InputAction(_message.Message):
    __slots__ = ("action", "name", "binding_paths", "type", "phase", "boolean", "integer", "float", "double", "vector2", "vector3", "quaternion", "raw", "press_point", "device_update_age")
    ACTION_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    BINDING_PATHS_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    PHASE_FIELD_NUMBER: _ClassVar[int]
    BOOLEAN_FIELD_NUMBER: _ClassVar[int]
    INTEGER_FIELD_NUMBER: _ClassVar[int]
    FLOAT_FIELD_NUMBER: _ClassVar[int]
    DOUBLE_FIELD_NUMBER: _ClassVar[int]
    VECTOR2_FIELD_NUMBER: _ClassVar[int]
    VECTOR3_FIELD_NUMBER: _ClassVar[int]
    QUATERNION_FIELD_NUMBER: _ClassVar[int]
    RAW_FIELD_NUMBER: _ClassVar[int]
    PRESS_POINT_FIELD_NUMBER: _ClassVar[int]
    DEVICE_UPDATE_AGE_FIELD_NUMBER: _ClassVar[int]
    action: int
    name: str
    binding_paths: _containers.RepeatedScalarFieldContainer[str]
    type: InputActionType
    phase: InputActionPhase
    boolean: bool
    integer: int
    float: float
    double: float
    vector2: _vector2_pb2.Vector2
    vector3: _vector3_pb2.Vector3
    quaternion: _quaternion_pb2.Quaternion
    raw: RawValue
    press_point: float
    device_update_age: int
    def __init__(self, action: _Optional[int] = ..., name: _Optional[str] = ..., binding_paths: _Optional[_Iterable[str]] = ..., type: _Optional[_Union[InputActionType, str]] = ..., phase: _Optional[_Union[InputActionPhase, str]] = ..., boolean: bool = ..., integer: _Optional[int] = ..., float: _Optional[float] = ..., double: _Optional[float] = ..., vector2: _Optional[_Union[_vector2_pb2.Vector2, _Mapping]] = ..., vector3: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., quaternion: _Optional[_Union[_quaternion_pb2.Quaternion, _Mapping]] = ..., raw: _Optional[_Union[RawValue, _Mapping]] = ..., press_point: _Optional[float] = ..., device_update_age: _Optional[int] = ...) -> None: ...

class InputActionDescription(_message.Message):
    __slots__ = ("id", "name", "binding_paths", "type")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    BINDING_PATHS_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    id: int
    name: str
    binding_paths: _containers.RepeatedScalarFieldContainer[str]
    type: InputActionType
    def __init__(self, id: _Optional[int] = ..., name: _Optional[str] = ..., binding_paths: _Optional[_Iterable[str]] = ..., type: _Optional[_Union[InputActionType, str]] = ...) -> None: ...

class InputActionControls(_message.Message):
    __slots__ = ("action", "controls")
    ACTION_FIELD_NUMBER: _ClassVar[int]
    CONTROLS_FIELD_NUMBER: _ClassVar[int]
    action: str
    controls: _containers.RepeatedCompositeFieldContainer[InputActionControl]
    def __init__(self, action: _Optional[str] = ..., controls: _Optional[_Iterable[_Union[InputActionControl, _Mapping]]] = ...) -> None: ...

class InputActionControl(_message.Message):
    __slots__ = ("path", "binding_index", "device", "space", "part")
    PATH_FIELD_NUMBER: _ClassVar[int]
    BINDING_INDEX_FIELD_NUMBER: _ClassVar[int]
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    SPACE_FIELD_NUMBER: _ClassVar[int]
    PART_FIELD_NUMBER: _ClassVar[int]
    path: str
    binding_index: int
    device: int
    space: ControlSpace
    part: str
    def __init__(self, path: _Optional[str] = ..., binding_index: _Optional[int] = ..., device: _Optional[int] = ..., space: _Optional[_Union[ControlSpace, str]] = ..., part: _Optional[str] = ...) -> None: ...

class RawValue(_message.Message):
    __slots__ = ("layout", "type", "data")
    LAYOUT_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    layout: int
    type: str
    data: bytes
    def __init__(self, layout: _Optional[int] = ..., type: _Optional[str] = ..., data: _Optional[bytes] = ...) -> None: ...

class RawValueLayout(_message.Message):
    __slots__ = ("id", "type", "size", "fields")
    ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    id: int
    type: str
    size: int
    fields: _containers.RepeatedCompositeFieldContainer[RawValueField]
    def __init__(self, id: _Optional[int] = ..., type: _Optional[str] = ..., size: _Optional[int] = ..., fields: _Optional[_Iterable[_Union[RawValueField, _Mapping]]] = ...) -> None: ...

class RawValueField(_message.Message):
    __slots__ = ("name", "offset", "type", "count", "enumeration")
    NAME_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    ENUMERATION_FIELD_NUMBER: _ClassVar[int]
    name: str
    offset: int
    type: ScalarType
    count: int
    enumeration: EnumDescription
    def __init__(self, name: _Optional[str] = ..., offset: _Optional[int] = ..., type: _Optional[_Union[ScalarType, str]] = ..., count: _Optional[int] = ..., enumeration: _Optional[_Union[EnumDescription, _Mapping]] = ...) -> None: ...

class EnumDescription(_message.Message):
    __slots__ = ("flags", "members")
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    flags: bool
    members: _containers.RepeatedCompositeFieldContainer[EnumMember]
    def __init__(self, flags: bool = ..., members: _Optional[_Iterable[_Union[EnumMember, _Mapping]]] = ...) -> None: ...

class EnumMember(_message.Message):
    __slots__ = ("name", "value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: int
    def __init__(self, name: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
