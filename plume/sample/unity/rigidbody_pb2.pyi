from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RigidbodyCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class RigidbodyDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class RigidbodyUpdate(_message.Message):
    __slots__ = ("component", "mass", "drag", "angular_drag", "use_gravity", "is_kinematic", "detect_collisions", "constraints", "interpolation", "collision_detection_mode")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    MASS_FIELD_NUMBER: _ClassVar[int]
    DRAG_FIELD_NUMBER: _ClassVar[int]
    ANGULAR_DRAG_FIELD_NUMBER: _ClassVar[int]
    USE_GRAVITY_FIELD_NUMBER: _ClassVar[int]
    IS_KINEMATIC_FIELD_NUMBER: _ClassVar[int]
    DETECT_COLLISIONS_FIELD_NUMBER: _ClassVar[int]
    CONSTRAINTS_FIELD_NUMBER: _ClassVar[int]
    INTERPOLATION_FIELD_NUMBER: _ClassVar[int]
    COLLISION_DETECTION_MODE_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    mass: float
    drag: float
    angular_drag: float
    use_gravity: bool
    is_kinematic: bool
    detect_collisions: bool
    constraints: int
    interpolation: int
    collision_detection_mode: int
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., mass: _Optional[float] = ..., drag: _Optional[float] = ..., angular_drag: _Optional[float] = ..., use_gravity: bool = ..., is_kinematic: bool = ..., detect_collisions: bool = ..., constraints: _Optional[int] = ..., interpolation: _Optional[int] = ..., collision_detection_mode: _Optional[int] = ...) -> None: ...
