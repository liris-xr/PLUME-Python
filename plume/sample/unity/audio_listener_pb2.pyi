from plume.sample.unity import audio_source_pb2 as _audio_source_pb2
from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AudioListenerCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class AudioListenerDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class AudioListenerUpdate(_message.Message):
    __slots__ = ("component", "enabled", "velocity_update_mode")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_UPDATE_MODE_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    velocity_update_mode: _audio_source_pb2.AudioVelocityUpdateMode
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., velocity_update_mode: _Optional[_Union[_audio_source_pb2.AudioVelocityUpdateMode, str]] = ...) -> None: ...

class AudioListenerGlobalUpdate(_message.Message):
    __slots__ = ("volume", "pause")
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    PAUSE_FIELD_NUMBER: _ClassVar[int]
    volume: float
    pause: bool
    def __init__(self, volume: _Optional[float] = ..., pause: bool = ...) -> None: ...
