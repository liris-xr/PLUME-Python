from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import color_pb2 as _color_pb2
from plume.sample.common import vector3_pb2 as _vector3_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LocalVolumetricFogBlendingMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LOCAL_VOLUMETRIC_FOG_BLENDING_MODE_OVERWRITE: _ClassVar[LocalVolumetricFogBlendingMode]
    LOCAL_VOLUMETRIC_FOG_BLENDING_MODE_UNSPECIFIED: _ClassVar[LocalVolumetricFogBlendingMode]
    LOCAL_VOLUMETRIC_FOG_BLENDING_MODE_ADDITIVE: _ClassVar[LocalVolumetricFogBlendingMode]
    LOCAL_VOLUMETRIC_FOG_BLENDING_MODE_MULTIPLY: _ClassVar[LocalVolumetricFogBlendingMode]
    LOCAL_VOLUMETRIC_FOG_BLENDING_MODE_MIN: _ClassVar[LocalVolumetricFogBlendingMode]
    LOCAL_VOLUMETRIC_FOG_BLENDING_MODE_MAX: _ClassVar[LocalVolumetricFogBlendingMode]

class LocalVolumetricFogMaskMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LOCAL_VOLUMETRIC_FOG_MASK_MODE_TEXTURE: _ClassVar[LocalVolumetricFogMaskMode]
    LOCAL_VOLUMETRIC_FOG_MASK_MODE_UNSPECIFIED: _ClassVar[LocalVolumetricFogMaskMode]
    LOCAL_VOLUMETRIC_FOG_MASK_MODE_MATERIAL: _ClassVar[LocalVolumetricFogMaskMode]

class LocalVolumetricFogFalloffMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LOCAL_VOLUMETRIC_FOG_FALLOFF_MODE_LINEAR: _ClassVar[LocalVolumetricFogFalloffMode]
    LOCAL_VOLUMETRIC_FOG_FALLOFF_MODE_UNSPECIFIED: _ClassVar[LocalVolumetricFogFalloffMode]
    LOCAL_VOLUMETRIC_FOG_FALLOFF_MODE_EXPONENTIAL: _ClassVar[LocalVolumetricFogFalloffMode]
LOCAL_VOLUMETRIC_FOG_BLENDING_MODE_OVERWRITE: LocalVolumetricFogBlendingMode
LOCAL_VOLUMETRIC_FOG_BLENDING_MODE_UNSPECIFIED: LocalVolumetricFogBlendingMode
LOCAL_VOLUMETRIC_FOG_BLENDING_MODE_ADDITIVE: LocalVolumetricFogBlendingMode
LOCAL_VOLUMETRIC_FOG_BLENDING_MODE_MULTIPLY: LocalVolumetricFogBlendingMode
LOCAL_VOLUMETRIC_FOG_BLENDING_MODE_MIN: LocalVolumetricFogBlendingMode
LOCAL_VOLUMETRIC_FOG_BLENDING_MODE_MAX: LocalVolumetricFogBlendingMode
LOCAL_VOLUMETRIC_FOG_MASK_MODE_TEXTURE: LocalVolumetricFogMaskMode
LOCAL_VOLUMETRIC_FOG_MASK_MODE_UNSPECIFIED: LocalVolumetricFogMaskMode
LOCAL_VOLUMETRIC_FOG_MASK_MODE_MATERIAL: LocalVolumetricFogMaskMode
LOCAL_VOLUMETRIC_FOG_FALLOFF_MODE_LINEAR: LocalVolumetricFogFalloffMode
LOCAL_VOLUMETRIC_FOG_FALLOFF_MODE_UNSPECIFIED: LocalVolumetricFogFalloffMode
LOCAL_VOLUMETRIC_FOG_FALLOFF_MODE_EXPONENTIAL: LocalVolumetricFogFalloffMode

class LocalVolumetricFogCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class LocalVolumetricFogDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class LocalVolumetricFogUpdate(_message.Message):
    __slots__ = ("component", "enabled", "albedo", "mean_free_path", "blending_mode", "priority", "size", "volume_mask", "material_mask", "mask_mode", "texture_scrolling_speed", "texture_tiling", "texture_offset", "positive_fade", "negative_fade", "invert_fade", "distance_fade_start", "distance_fade_end", "falloff_mode")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    ALBEDO_FIELD_NUMBER: _ClassVar[int]
    MEAN_FREE_PATH_FIELD_NUMBER: _ClassVar[int]
    BLENDING_MODE_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    VOLUME_MASK_FIELD_NUMBER: _ClassVar[int]
    MATERIAL_MASK_FIELD_NUMBER: _ClassVar[int]
    MASK_MODE_FIELD_NUMBER: _ClassVar[int]
    TEXTURE_SCROLLING_SPEED_FIELD_NUMBER: _ClassVar[int]
    TEXTURE_TILING_FIELD_NUMBER: _ClassVar[int]
    TEXTURE_OFFSET_FIELD_NUMBER: _ClassVar[int]
    POSITIVE_FADE_FIELD_NUMBER: _ClassVar[int]
    NEGATIVE_FADE_FIELD_NUMBER: _ClassVar[int]
    INVERT_FADE_FIELD_NUMBER: _ClassVar[int]
    DISTANCE_FADE_START_FIELD_NUMBER: _ClassVar[int]
    DISTANCE_FADE_END_FIELD_NUMBER: _ClassVar[int]
    FALLOFF_MODE_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    albedo: _color_pb2.Color
    mean_free_path: float
    blending_mode: LocalVolumetricFogBlendingMode
    priority: int
    size: _vector3_pb2.Vector3
    volume_mask: _identifiers_pb2.AssetIdentifier
    material_mask: _identifiers_pb2.AssetIdentifier
    mask_mode: LocalVolumetricFogMaskMode
    texture_scrolling_speed: _vector3_pb2.Vector3
    texture_tiling: _vector3_pb2.Vector3
    texture_offset: _vector3_pb2.Vector3
    positive_fade: _vector3_pb2.Vector3
    negative_fade: _vector3_pb2.Vector3
    invert_fade: bool
    distance_fade_start: float
    distance_fade_end: float
    falloff_mode: LocalVolumetricFogFalloffMode
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., albedo: _Optional[_Union[_color_pb2.Color, _Mapping]] = ..., mean_free_path: _Optional[float] = ..., blending_mode: _Optional[_Union[LocalVolumetricFogBlendingMode, str]] = ..., priority: _Optional[int] = ..., size: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., volume_mask: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., material_mask: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., mask_mode: _Optional[_Union[LocalVolumetricFogMaskMode, str]] = ..., texture_scrolling_speed: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., texture_tiling: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., texture_offset: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., positive_fade: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., negative_fade: _Optional[_Union[_vector3_pb2.Vector3, _Mapping]] = ..., invert_fade: bool = ..., distance_fade_start: _Optional[float] = ..., distance_fade_end: _Optional[float] = ..., falloff_mode: _Optional[_Union[LocalVolumetricFogFalloffMode, str]] = ...) -> None: ...
