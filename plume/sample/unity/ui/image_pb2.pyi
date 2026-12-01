from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ImageType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    IMAGE_TYPE_SIMPLE: _ClassVar[ImageType]
    IMAGE_TYPE_UNSPECIFIED: _ClassVar[ImageType]
    IMAGE_TYPE_SLICED: _ClassVar[ImageType]
    IMAGE_TYPE_TILED: _ClassVar[ImageType]
    IMAGE_TYPE_FILLED: _ClassVar[ImageType]

class ImageFillMethod(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    IMAGE_FILL_METHOD_HORIZONTAL: _ClassVar[ImageFillMethod]
    IMAGE_FILL_METHOD_VERTICAL: _ClassVar[ImageFillMethod]
    IMAGE_FILL_METHOD_RADIAL_90: _ClassVar[ImageFillMethod]
    IMAGE_FILL_METHOD_RADIAL_180: _ClassVar[ImageFillMethod]
    IMAGE_FILL_METHOD_RADIAL_360: _ClassVar[ImageFillMethod]
IMAGE_TYPE_SIMPLE: ImageType
IMAGE_TYPE_UNSPECIFIED: ImageType
IMAGE_TYPE_SLICED: ImageType
IMAGE_TYPE_TILED: ImageType
IMAGE_TYPE_FILLED: ImageType
IMAGE_FILL_METHOD_HORIZONTAL: ImageFillMethod
IMAGE_FILL_METHOD_VERTICAL: ImageFillMethod
IMAGE_FILL_METHOD_RADIAL_90: ImageFillMethod
IMAGE_FILL_METHOD_RADIAL_180: ImageFillMethod
IMAGE_FILL_METHOD_RADIAL_360: ImageFillMethod

class ImageCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class ImageDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class ImageUpdate(_message.Message):
    __slots__ = ("component", "sprite", "type", "preserve_aspect", "fill_center", "fill_method", "fill_amount", "fill_clockwise", "fill_origin", "use_sprite_mesh", "pixels_per_unit_multiplier")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    SPRITE_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    PRESERVE_ASPECT_FIELD_NUMBER: _ClassVar[int]
    FILL_CENTER_FIELD_NUMBER: _ClassVar[int]
    FILL_METHOD_FIELD_NUMBER: _ClassVar[int]
    FILL_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    FILL_CLOCKWISE_FIELD_NUMBER: _ClassVar[int]
    FILL_ORIGIN_FIELD_NUMBER: _ClassVar[int]
    USE_SPRITE_MESH_FIELD_NUMBER: _ClassVar[int]
    PIXELS_PER_UNIT_MULTIPLIER_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    sprite: _identifiers_pb2.AssetIdentifier
    type: ImageType
    preserve_aspect: bool
    fill_center: bool
    fill_method: ImageFillMethod
    fill_amount: float
    fill_clockwise: bool
    fill_origin: int
    use_sprite_mesh: bool
    pixels_per_unit_multiplier: float
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., sprite: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., type: _Optional[_Union[ImageType, str]] = ..., preserve_aspect: bool = ..., fill_center: bool = ..., fill_method: _Optional[_Union[ImageFillMethod, str]] = ..., fill_amount: _Optional[float] = ..., fill_clockwise: bool = ..., fill_origin: _Optional[int] = ..., use_sprite_mesh: bool = ..., pixels_per_unit_multiplier: _Optional[float] = ...) -> None: ...
