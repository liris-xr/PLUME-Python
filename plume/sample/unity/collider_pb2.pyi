from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import vector3_pb2 as _vector3_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class BoxColliderCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class SphereColliderCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class CapsuleColliderCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class MeshColliderCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class CharacterControllerCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class ColliderDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class ColliderProperties(_message.Message):
    __slots__ = ("enabled", "is_trigger", "material", "contact_offset")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    IS_TRIGGER_FIELD_NUMBER: _ClassVar[int]
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    CONTACT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    is_trigger: bool
    material: _identifiers_pb2.AssetIdentifier
    contact_offset: float
    def __init__(self, enabled: bool = ..., is_trigger: bool = ..., material: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., contact_offset: _Optional[float] = ...) -> None: ...

class BoxColliderUpdate(_message.Message):
    __slots__ = ("component", "collider", "center", "size")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    COLLIDER_FIELD_NUMBER: _ClassVar[int]
    CENTER_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    collider: ColliderProperties
    center: _vector3_pb2.Vector3
    size: _vector3_pb2.Vector3
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., collider: _Optional[_Union[ColliderProperties, _Mapping]] = ..., center: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., size: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ...) -> None: ...

class SphereColliderUpdate(_message.Message):
    __slots__ = ("component", "collider", "center", "radius")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    COLLIDER_FIELD_NUMBER: _ClassVar[int]
    CENTER_FIELD_NUMBER: _ClassVar[int]
    RADIUS_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    collider: ColliderProperties
    center: _vector3_pb2.Vector3
    radius: float
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., collider: _Optional[_Union[ColliderProperties, _Mapping]] = ..., center: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., radius: _Optional[float] = ...) -> None: ...

class CapsuleColliderUpdate(_message.Message):
    __slots__ = ("component", "collider", "center", "radius", "height", "direction")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    COLLIDER_FIELD_NUMBER: _ClassVar[int]
    CENTER_FIELD_NUMBER: _ClassVar[int]
    RADIUS_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    collider: ColliderProperties
    center: _vector3_pb2.Vector3
    radius: float
    height: float
    direction: int
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., collider: _Optional[_Union[ColliderProperties, _Mapping]] = ..., center: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., radius: _Optional[float] = ..., height: _Optional[float] = ..., direction: _Optional[int] = ...) -> None: ...

class MeshColliderUpdate(_message.Message):
    __slots__ = ("component", "collider", "shared_mesh", "convex")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    COLLIDER_FIELD_NUMBER: _ClassVar[int]
    SHARED_MESH_FIELD_NUMBER: _ClassVar[int]
    CONVEX_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    collider: ColliderProperties
    shared_mesh: _identifiers_pb2.AssetIdentifier
    convex: bool
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., collider: _Optional[_Union[ColliderProperties, _Mapping]] = ..., shared_mesh: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., convex: bool = ...) -> None: ...

class CharacterControllerUpdate(_message.Message):
    __slots__ = ("component", "collider", "center", "radius", "height", "slope_limit", "step_offset", "skin_width", "min_move_distance")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    COLLIDER_FIELD_NUMBER: _ClassVar[int]
    CENTER_FIELD_NUMBER: _ClassVar[int]
    RADIUS_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    SLOPE_LIMIT_FIELD_NUMBER: _ClassVar[int]
    STEP_OFFSET_FIELD_NUMBER: _ClassVar[int]
    SKIN_WIDTH_FIELD_NUMBER: _ClassVar[int]
    MIN_MOVE_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    collider: ColliderProperties
    center: _vector3_pb2.Vector3
    radius: float
    height: float
    slope_limit: float
    step_offset: float
    skin_width: float
    min_move_distance: float
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., collider: _Optional[_Union[ColliderProperties, _Mapping]] = ..., center: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., radius: _Optional[float] = ..., height: _Optional[float] = ..., slope_limit: _Optional[float] = ..., step_offset: _Optional[float] = ..., skin_width: _Optional[float] = ..., min_move_distance: _Optional[float] = ...) -> None: ...
