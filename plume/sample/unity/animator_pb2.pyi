from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AnimatorCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class AnimatorDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class AnimatorUpdate(_message.Message):
    __slots__ = ("component", "enabled", "controller", "speed", "parameters", "layers")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    CONTROLLER_FIELD_NUMBER: _ClassVar[int]
    SPEED_FIELD_NUMBER: _ClassVar[int]
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    LAYERS_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    controller: _identifiers_pb2.AssetIdentifier
    speed: float
    parameters: _containers.RepeatedCompositeFieldContainer[AnimatorParameter]
    layers: _containers.RepeatedCompositeFieldContainer[AnimatorLayerState]
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., controller: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., speed: _Optional[float] = ..., parameters: _Optional[_Iterable[_Union[AnimatorParameter, _Mapping]]] = ..., layers: _Optional[_Iterable[_Union[AnimatorLayerState, _Mapping]]] = ...) -> None: ...

class AnimatorParameter(_message.Message):
    __slots__ = ("name", "float_value", "int_value", "bool_value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    FLOAT_VALUE_FIELD_NUMBER: _ClassVar[int]
    INT_VALUE_FIELD_NUMBER: _ClassVar[int]
    BOOL_VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    float_value: float
    int_value: int
    bool_value: bool
    def __init__(self, name: _Optional[str] = ..., float_value: _Optional[float] = ..., int_value: _Optional[int] = ..., bool_value: bool = ...) -> None: ...

class AnimatorLayerState(_message.Message):
    __slots__ = ("layer", "state_full_path_hash", "clip", "weight")
    LAYER_FIELD_NUMBER: _ClassVar[int]
    STATE_FULL_PATH_HASH_FIELD_NUMBER: _ClassVar[int]
    CLIP_FIELD_NUMBER: _ClassVar[int]
    WEIGHT_FIELD_NUMBER: _ClassVar[int]
    layer: int
    state_full_path_hash: int
    clip: str
    weight: float
    def __init__(self, layer: _Optional[int] = ..., state_full_path_hash: _Optional[int] = ..., clip: _Optional[str] = ..., weight: _Optional[float] = ...) -> None: ...

class AnimationEventFired(_message.Message):
    __slots__ = ("component", "function_name", "clip", "time", "string_parameter", "float_parameter", "int_parameter", "object_reference_parameter")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_NAME_FIELD_NUMBER: _ClassVar[int]
    CLIP_FIELD_NUMBER: _ClassVar[int]
    TIME_FIELD_NUMBER: _ClassVar[int]
    STRING_PARAMETER_FIELD_NUMBER: _ClassVar[int]
    FLOAT_PARAMETER_FIELD_NUMBER: _ClassVar[int]
    INT_PARAMETER_FIELD_NUMBER: _ClassVar[int]
    OBJECT_REFERENCE_PARAMETER_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    function_name: str
    clip: str
    time: float
    string_parameter: str
    float_parameter: float
    int_parameter: int
    object_reference_parameter: _identifiers_pb2.AssetIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., function_name: _Optional[str] = ..., clip: _Optional[str] = ..., time: _Optional[float] = ..., string_parameter: _Optional[str] = ..., float_parameter: _Optional[float] = ..., int_parameter: _Optional[int] = ..., object_reference_parameter: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ...) -> None: ...
