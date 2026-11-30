from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import animation_curve_pb2 as _animation_curve_pb2
from plume.sample.common import color_pb2 as _color_pb2
from plume.sample.common import matrix4x4_pb2 as _matrix4x4_pb2
from plume.sample.common import vector2_pb2 as _vector2_pb2
from plume.sample.common import vector3_pb2 as _vector3_pb2
from plume.sample.common import vector4_pb2 as _vector4_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class VisualEffectCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class VisualEffectDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class VisualEffectUpdate(_message.Message):
    __slots__ = ("component", "enabled", "visual_effect_asset", "start_seed", "reset_seed_on_play", "initial_event_name", "play_rate", "pause", "properties")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    VISUAL_EFFECT_ASSET_FIELD_NUMBER: _ClassVar[int]
    START_SEED_FIELD_NUMBER: _ClassVar[int]
    RESET_SEED_ON_PLAY_FIELD_NUMBER: _ClassVar[int]
    INITIAL_EVENT_NAME_FIELD_NUMBER: _ClassVar[int]
    PLAY_RATE_FIELD_NUMBER: _ClassVar[int]
    PAUSE_FIELD_NUMBER: _ClassVar[int]
    PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    visual_effect_asset: _identifiers_pb2.AssetIdentifier
    start_seed: int
    reset_seed_on_play: bool
    initial_event_name: str
    play_rate: float
    pause: bool
    properties: _containers.RepeatedCompositeFieldContainer[VisualEffectProperty]
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., visual_effect_asset: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., start_seed: _Optional[int] = ..., reset_seed_on_play: bool = ..., initial_event_name: _Optional[str] = ..., play_rate: _Optional[float] = ..., pause: bool = ..., properties: _Optional[_Iterable[_Union[VisualEffectProperty, _Mapping]]] = ...) -> None: ...

class VisualEffectEvent(_message.Message):
    __slots__ = ("component", "send_event_name", "reinit")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    SEND_EVENT_NAME_FIELD_NUMBER: _ClassVar[int]
    REINIT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    send_event_name: str
    reinit: bool
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., send_event_name: _Optional[str] = ..., reinit: bool = ...) -> None: ...

class VisualEffectProperty(_message.Message):
    __slots__ = ("name", "bool_value", "int_value", "uint_value", "float_value", "vector2_value", "vector3_value", "vector4_value", "matrix_value", "animation_curve_value", "gradient_value", "texture_value", "mesh_value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    BOOL_VALUE_FIELD_NUMBER: _ClassVar[int]
    INT_VALUE_FIELD_NUMBER: _ClassVar[int]
    UINT_VALUE_FIELD_NUMBER: _ClassVar[int]
    FLOAT_VALUE_FIELD_NUMBER: _ClassVar[int]
    VECTOR2_VALUE_FIELD_NUMBER: _ClassVar[int]
    VECTOR3_VALUE_FIELD_NUMBER: _ClassVar[int]
    VECTOR4_VALUE_FIELD_NUMBER: _ClassVar[int]
    MATRIX_VALUE_FIELD_NUMBER: _ClassVar[int]
    ANIMATION_CURVE_VALUE_FIELD_NUMBER: _ClassVar[int]
    GRADIENT_VALUE_FIELD_NUMBER: _ClassVar[int]
    TEXTURE_VALUE_FIELD_NUMBER: _ClassVar[int]
    MESH_VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    bool_value: bool
    int_value: int
    uint_value: int
    float_value: float
    vector2_value: _vector2_pb2.Vector2
    vector3_value: _vector3_pb2.Vector3
    vector4_value: _vector4_pb2.Vector4
    matrix_value: _matrix4x4_pb2.Matrix4x4
    animation_curve_value: _animation_curve_pb2.AnimationCurve
    gradient_value: _color_pb2.ColorGradient
    texture_value: _identifiers_pb2.AssetIdentifier
    mesh_value: _identifiers_pb2.AssetIdentifier
    def __init__(self, name: _Optional[str] = ..., bool_value: bool = ..., int_value: _Optional[int] = ..., uint_value: _Optional[int] = ..., float_value: _Optional[float] = ..., vector2_value: _Optional[_Union[_vector2_pb2.Vector2, _Mapping]] = ..., vector3_value: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., vector4_value: _Optional[_Union[_vector4_pb2.Vector4, _Mapping]] = ..., matrix_value: _Optional[_Union[_matrix4x4_pb2.Matrix4x4, _Mapping]] = ..., animation_curve_value: _Optional[_Union[_animation_curve_pb2.AnimationCurve, _Mapping]] = ..., gradient_value: _Optional[_Union[_color_pb2.ColorGradient, _Mapping]] = ..., texture_value: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., mesh_value: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ...) -> None: ...
