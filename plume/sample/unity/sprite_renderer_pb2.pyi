from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.unity import line_renderer_pb2 as _line_renderer_pb2
from plume.sample.common import color_pb2 as _color_pb2
from plume.sample.common import vector2_pb2 as _vector2_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SpriteDrawMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SPRITE_DRAW_MODE_SIMPLE: _ClassVar[SpriteDrawMode]
    SPRITE_DRAW_MODE_UNSPECIFIED: _ClassVar[SpriteDrawMode]
    SPRITE_DRAW_MODE_SLICED: _ClassVar[SpriteDrawMode]
    SPRITE_DRAW_MODE_TILED: _ClassVar[SpriteDrawMode]

class SpriteTileMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SPRITE_TILE_MODE_CONTINUOUS: _ClassVar[SpriteTileMode]
    SPRITE_TILE_MODE_UNSPECIFIED: _ClassVar[SpriteTileMode]
    SPRITE_TILE_MODE_ADAPTIVE: _ClassVar[SpriteTileMode]

class SpriteSortPoint(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SPRITE_SORT_POINT_CENTER: _ClassVar[SpriteSortPoint]
    SPRITE_SORT_POINT_UNSPECIFIED: _ClassVar[SpriteSortPoint]
    SPRITE_SORT_POINT_PIVOT: _ClassVar[SpriteSortPoint]
SPRITE_DRAW_MODE_SIMPLE: SpriteDrawMode
SPRITE_DRAW_MODE_UNSPECIFIED: SpriteDrawMode
SPRITE_DRAW_MODE_SLICED: SpriteDrawMode
SPRITE_DRAW_MODE_TILED: SpriteDrawMode
SPRITE_TILE_MODE_CONTINUOUS: SpriteTileMode
SPRITE_TILE_MODE_UNSPECIFIED: SpriteTileMode
SPRITE_TILE_MODE_ADAPTIVE: SpriteTileMode
SPRITE_SORT_POINT_CENTER: SpriteSortPoint
SPRITE_SORT_POINT_UNSPECIFIED: SpriteSortPoint
SPRITE_SORT_POINT_PIVOT: SpriteSortPoint

class SpriteRendererCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class SpriteRendererDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class SpriteRendererUpdate(_message.Message):
    __slots__ = ("component", "sprite", "color", "flip_x", "flip_y", "draw_mode", "size", "tile_mode", "adaptive_mode_threshold", "mask_interaction", "sprite_sort_point")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    SPRITE_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    FLIP_X_FIELD_NUMBER: _ClassVar[int]
    FLIP_Y_FIELD_NUMBER: _ClassVar[int]
    DRAW_MODE_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    TILE_MODE_FIELD_NUMBER: _ClassVar[int]
    ADAPTIVE_MODE_THRESHOLD_FIELD_NUMBER: _ClassVar[int]
    MASK_INTERACTION_FIELD_NUMBER: _ClassVar[int]
    SPRITE_SORT_POINT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    sprite: _identifiers_pb2.AssetIdentifier
    color: _color_pb2.Color
    flip_x: bool
    flip_y: bool
    draw_mode: SpriteDrawMode
    size: _vector2_pb2.Vector2
    tile_mode: SpriteTileMode
    adaptive_mode_threshold: float
    mask_interaction: _line_renderer_pb2.MaskInteraction
    sprite_sort_point: SpriteSortPoint
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., sprite: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., color: _Optional[_Union[_color_pb2.Color, _Mapping]] = ..., flip_x: bool = ..., flip_y: bool = ..., draw_mode: _Optional[_Union[SpriteDrawMode, str]] = ..., size: _Optional[_Union[_vector2_pb2.Vector2, _Mapping]] = ..., tile_mode: _Optional[_Union[SpriteTileMode, str]] = ..., adaptive_mode_threshold: _Optional[float] = ..., mask_interaction: _Optional[_Union[_line_renderer_pb2.MaskInteraction, str]] = ..., sprite_sort_point: _Optional[_Union[SpriteSortPoint, str]] = ...) -> None: ...
