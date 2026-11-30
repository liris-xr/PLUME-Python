from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import rect_pb2 as _rect_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RawImageCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class RawImageDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class RawImageUpdate(_message.Message):
    __slots__ = ("component", "texture", "uv_rect")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    TEXTURE_FIELD_NUMBER: _ClassVar[int]
    UV_RECT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    texture: _identifiers_pb2.AssetIdentifier
    uv_rect: _rect_pb2.Rect
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., texture: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., uv_rect: _Optional[_Union[_rect_pb2.Rect, _Mapping]] = ...) -> None: ...
