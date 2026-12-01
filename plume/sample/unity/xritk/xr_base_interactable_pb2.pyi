from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class XRBaseInteractableCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class XRBaseInteractableDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class XRBaseInteractableUpdate(_message.Message):
    __slots__ = ("component", "enabled", "hovering", "selecting")
    class Interactors(_message.Message):
        __slots__ = ("ids",)
        IDS_FIELD_NUMBER: _ClassVar[int]
        ids: _containers.RepeatedCompositeFieldContainer[_identifiers_pb2.ComponentIdentifier]
        def __init__(self, ids: _Optional[_Iterable[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]]] = ...) -> None: ...
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    HOVERING_FIELD_NUMBER: _ClassVar[int]
    SELECTING_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    hovering: XRBaseInteractableUpdate.Interactors
    selecting: XRBaseInteractableUpdate.Interactors
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., hovering: _Optional[_Union[XRBaseInteractableUpdate.Interactors, _Mapping]] = ..., selecting: _Optional[_Union[XRBaseInteractableUpdate.Interactors, _Mapping]] = ...) -> None: ...
