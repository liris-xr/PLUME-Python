from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.unity import line_renderer_pb2 as _line_renderer_pb2
from plume.sample.common import animation_curve_pb2 as _animation_curve_pb2
from plume.sample.common import color_pb2 as _color_pb2
from plume.sample.common import vector2_pb2 as _vector2_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class TrailRendererCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class TrailRendererDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class TrailRendererPositionsUpdate(_message.Message):
    __slots__ = ("component", "positions")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    POSITIONS_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    positions: _containers.RepeatedScalarFieldContainer[float]
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., positions: _Optional[_Iterable[float]] = ...) -> None: ...

class TrailRendererUpdate(_message.Message):
    __slots__ = ("component", "emitting", "time", "min_vertex_distance", "width_curve", "width_multiplier", "color", "corner_vertices", "end_cap_vertices", "alignment", "texture_mode", "texture_scale", "shadow_bias", "generate_lighting_data", "mask_interaction")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    EMITTING_FIELD_NUMBER: _ClassVar[int]
    TIME_FIELD_NUMBER: _ClassVar[int]
    MIN_VERTEX_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    WIDTH_CURVE_FIELD_NUMBER: _ClassVar[int]
    WIDTH_MULTIPLIER_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    CORNER_VERTICES_FIELD_NUMBER: _ClassVar[int]
    END_CAP_VERTICES_FIELD_NUMBER: _ClassVar[int]
    ALIGNMENT_FIELD_NUMBER: _ClassVar[int]
    TEXTURE_MODE_FIELD_NUMBER: _ClassVar[int]
    TEXTURE_SCALE_FIELD_NUMBER: _ClassVar[int]
    SHADOW_BIAS_FIELD_NUMBER: _ClassVar[int]
    GENERATE_LIGHTING_DATA_FIELD_NUMBER: _ClassVar[int]
    MASK_INTERACTION_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    emitting: bool
    time: float
    min_vertex_distance: float
    width_curve: _animation_curve_pb2.AnimationCurve
    width_multiplier: float
    color: _color_pb2.ColorGradient
    corner_vertices: int
    end_cap_vertices: int
    alignment: _line_renderer_pb2.Alignment
    texture_mode: _line_renderer_pb2.TextureMode
    texture_scale: _vector2_pb2.Vector2
    shadow_bias: float
    generate_lighting_data: bool
    mask_interaction: _line_renderer_pb2.MaskInteraction
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., emitting: bool = ..., time: _Optional[float] = ..., min_vertex_distance: _Optional[float] = ..., width_curve: _Optional[_Union[_animation_curve_pb2.AnimationCurve, _Mapping]] = ..., width_multiplier: _Optional[float] = ..., color: _Optional[_Union[_color_pb2.ColorGradient, _Mapping]] = ..., corner_vertices: _Optional[int] = ..., end_cap_vertices: _Optional[int] = ..., alignment: _Optional[_Union[_line_renderer_pb2.Alignment, str]] = ..., texture_mode: _Optional[_Union[_line_renderer_pb2.TextureMode, str]] = ..., texture_scale: _Optional[_Union[_vector2_pb2.Vector2, _Mapping]] = ..., shadow_bias: _Optional[float] = ..., generate_lighting_data: bool = ..., mask_interaction: _Optional[_Union[_line_renderer_pb2.MaskInteraction, str]] = ...) -> None: ...
