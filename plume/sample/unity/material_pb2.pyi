from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import color_pb2 as _color_pb2
from plume.sample.common import vector4_pb2 as _vector4_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MaterialCreate(_message.Message):
    __slots__ = ("material", "source_material", "shader")
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    SOURCE_MATERIAL_FIELD_NUMBER: _ClassVar[int]
    SHADER_FIELD_NUMBER: _ClassVar[int]
    material: _identifiers_pb2.AssetIdentifier
    source_material: _identifiers_pb2.AssetIdentifier
    shader: _identifiers_pb2.AssetIdentifier
    def __init__(self, material: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., source_material: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., shader: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ...) -> None: ...

class MaterialDestroy(_message.Message):
    __slots__ = ("material",)
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    material: _identifiers_pb2.AssetIdentifier
    def __init__(self, material: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ...) -> None: ...

class MaterialUpdate(_message.Message):
    __slots__ = ("material", "shader", "render_queue", "properties", "enabled_keywords", "disabled_keywords")
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    SHADER_FIELD_NUMBER: _ClassVar[int]
    RENDER_QUEUE_FIELD_NUMBER: _ClassVar[int]
    PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    ENABLED_KEYWORDS_FIELD_NUMBER: _ClassVar[int]
    DISABLED_KEYWORDS_FIELD_NUMBER: _ClassVar[int]
    material: _identifiers_pb2.AssetIdentifier
    shader: _identifiers_pb2.AssetIdentifier
    render_queue: int
    properties: _containers.RepeatedCompositeFieldContainer[MaterialProperty]
    enabled_keywords: _containers.RepeatedScalarFieldContainer[str]
    disabled_keywords: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, material: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., shader: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., render_queue: _Optional[int] = ..., properties: _Optional[_Iterable[_Union[MaterialProperty, _Mapping]]] = ..., enabled_keywords: _Optional[_Iterable[str]] = ..., disabled_keywords: _Optional[_Iterable[str]] = ...) -> None: ...

class RendererPropertyBlockUpdate(_message.Message):
    __slots__ = ("component", "material_index", "properties")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    MATERIAL_INDEX_FIELD_NUMBER: _ClassVar[int]
    PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    material_index: int
    properties: _containers.RepeatedCompositeFieldContainer[MaterialProperty]
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., material_index: _Optional[int] = ..., properties: _Optional[_Iterable[_Union[MaterialProperty, _Mapping]]] = ...) -> None: ...

class MaterialProperty(_message.Message):
    __slots__ = ("name", "float_value", "int_value", "color_value", "vector_value", "texture_value", "texture_scale_offset_value")
    NAME_FIELD_NUMBER: _ClassVar[int]
    FLOAT_VALUE_FIELD_NUMBER: _ClassVar[int]
    INT_VALUE_FIELD_NUMBER: _ClassVar[int]
    COLOR_VALUE_FIELD_NUMBER: _ClassVar[int]
    VECTOR_VALUE_FIELD_NUMBER: _ClassVar[int]
    TEXTURE_VALUE_FIELD_NUMBER: _ClassVar[int]
    TEXTURE_SCALE_OFFSET_VALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    float_value: float
    int_value: int
    color_value: _color_pb2.Color
    vector_value: _vector4_pb2.Vector4
    texture_value: _identifiers_pb2.AssetIdentifier
    texture_scale_offset_value: _vector4_pb2.Vector4
    def __init__(self, name: _Optional[str] = ..., float_value: _Optional[float] = ..., int_value: _Optional[int] = ..., color_value: _Optional[_Union[_color_pb2.Color, _Mapping]] = ..., vector_value: _Optional[_Union[_vector4_pb2.Vector4, _Mapping]] = ..., texture_value: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., texture_scale_offset_value: _Optional[_Union[_vector4_pb2.Vector4, _Mapping]] = ...) -> None: ...
