from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SubEmitterType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SUB_EMITTER_TYPE_BIRTH: _ClassVar[SubEmitterType]
    SUB_EMITTER_TYPE_UNSPECIFIED: _ClassVar[SubEmitterType]
    SUB_EMITTER_TYPE_COLLISION: _ClassVar[SubEmitterType]
    SUB_EMITTER_TYPE_DEATH: _ClassVar[SubEmitterType]
    SUB_EMITTER_TYPE_TRIGGER: _ClassVar[SubEmitterType]
    SUB_EMITTER_TYPE_MANUAL: _ClassVar[SubEmitterType]
SUB_EMITTER_TYPE_BIRTH: SubEmitterType
SUB_EMITTER_TYPE_UNSPECIFIED: SubEmitterType
SUB_EMITTER_TYPE_COLLISION: SubEmitterType
SUB_EMITTER_TYPE_DEATH: SubEmitterType
SUB_EMITTER_TYPE_TRIGGER: SubEmitterType
SUB_EMITTER_TYPE_MANUAL: SubEmitterType

class ParticleSystemCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class ParticleSystemDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class ParticleSystemUpdate(_message.Message):
    __slots__ = ("component", "source", "source_path", "source_scene_system", "sub_emitters")
    class ExportedSystem(_message.Message):
        __slots__ = ("scene_guid", "component_guid")
        SCENE_GUID_FIELD_NUMBER: _ClassVar[int]
        COMPONENT_GUID_FIELD_NUMBER: _ClassVar[int]
        scene_guid: str
        component_guid: str
        def __init__(self, scene_guid: _Optional[str] = ..., component_guid: _Optional[str] = ...) -> None: ...
    class SubEmitters(_message.Message):
        __slots__ = ("sub_emitters",)
        SUB_EMITTERS_FIELD_NUMBER: _ClassVar[int]
        sub_emitters: _containers.RepeatedCompositeFieldContainer[SubEmitter]
        def __init__(self, sub_emitters: _Optional[_Iterable[_Union[SubEmitter, _Mapping]]] = ...) -> None: ...
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_PATH_FIELD_NUMBER: _ClassVar[int]
    SOURCE_SCENE_SYSTEM_FIELD_NUMBER: _ClassVar[int]
    SUB_EMITTERS_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    source: _identifiers_pb2.AssetIdentifier
    source_path: str
    source_scene_system: ParticleSystemUpdate.ExportedSystem
    sub_emitters: ParticleSystemUpdate.SubEmitters
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., source: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., source_path: _Optional[str] = ..., source_scene_system: _Optional[_Union[ParticleSystemUpdate.ExportedSystem, _Mapping]] = ..., sub_emitters: _Optional[_Union[ParticleSystemUpdate.SubEmitters, _Mapping]] = ...) -> None: ...

class SubEmitter(_message.Message):
    __slots__ = ("system", "type", "properties", "emit_probability")
    SYSTEM_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    EMIT_PROBABILITY_FIELD_NUMBER: _ClassVar[int]
    system: _identifiers_pb2.ComponentIdentifier
    type: SubEmitterType
    properties: int
    emit_probability: float
    def __init__(self, system: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., type: _Optional[_Union[SubEmitterType, str]] = ..., properties: _Optional[int] = ..., emit_probability: _Optional[float] = ...) -> None: ...

class ParticleSystemEvent(_message.Message):
    __slots__ = ("component", "play", "stop", "pause", "clear", "emit", "simulate")
    class Play(_message.Message):
        __slots__ = ("random_seed",)
        RANDOM_SEED_FIELD_NUMBER: _ClassVar[int]
        random_seed: int
        def __init__(self, random_seed: _Optional[int] = ...) -> None: ...
    class Stop(_message.Message):
        __slots__ = ("clear",)
        CLEAR_FIELD_NUMBER: _ClassVar[int]
        clear: bool
        def __init__(self, clear: bool = ...) -> None: ...
    class Pause(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class Clear(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class Emit(_message.Message):
        __slots__ = ("count",)
        COUNT_FIELD_NUMBER: _ClassVar[int]
        count: int
        def __init__(self, count: _Optional[int] = ...) -> None: ...
    class Simulate(_message.Message):
        __slots__ = ("time", "restart", "fixed_time_step")
        TIME_FIELD_NUMBER: _ClassVar[int]
        RESTART_FIELD_NUMBER: _ClassVar[int]
        FIXED_TIME_STEP_FIELD_NUMBER: _ClassVar[int]
        time: float
        restart: bool
        fixed_time_step: bool
        def __init__(self, time: _Optional[float] = ..., restart: bool = ..., fixed_time_step: bool = ...) -> None: ...
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    PLAY_FIELD_NUMBER: _ClassVar[int]
    STOP_FIELD_NUMBER: _ClassVar[int]
    PAUSE_FIELD_NUMBER: _ClassVar[int]
    CLEAR_FIELD_NUMBER: _ClassVar[int]
    EMIT_FIELD_NUMBER: _ClassVar[int]
    SIMULATE_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    play: ParticleSystemEvent.Play
    stop: ParticleSystemEvent.Stop
    pause: ParticleSystemEvent.Pause
    clear: ParticleSystemEvent.Clear
    emit: ParticleSystemEvent.Emit
    simulate: ParticleSystemEvent.Simulate
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., play: _Optional[_Union[ParticleSystemEvent.Play, _Mapping]] = ..., stop: _Optional[_Union[ParticleSystemEvent.Stop, _Mapping]] = ..., pause: _Optional[_Union[ParticleSystemEvent.Pause, _Mapping]] = ..., clear: _Optional[_Union[ParticleSystemEvent.Clear, _Mapping]] = ..., emit: _Optional[_Union[ParticleSystemEvent.Emit, _Mapping]] = ..., simulate: _Optional[_Union[ParticleSystemEvent.Simulate, _Mapping]] = ...) -> None: ...
