from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class StaticLightingSkyCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class StaticLightingSkyDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class StaticLightingSkyUpdate(_message.Message):
    __slots__ = ("component", "enabled", "profile", "static_lighting_sky_unique_id", "static_lighting_clouds_unique_id")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    STATIC_LIGHTING_SKY_UNIQUE_ID_FIELD_NUMBER: _ClassVar[int]
    STATIC_LIGHTING_CLOUDS_UNIQUE_ID_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    profile: _identifiers_pb2.AssetIdentifier
    static_lighting_sky_unique_id: int
    static_lighting_clouds_unique_id: int
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., profile: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., static_lighting_sky_unique_id: _Optional[int] = ..., static_lighting_clouds_unique_id: _Optional[int] = ...) -> None: ...
