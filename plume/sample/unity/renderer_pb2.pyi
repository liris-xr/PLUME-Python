from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.unity import rendering_pb2 as _rendering_pb2
from plume.sample.common import bounds_pb2 as _bounds_pb2
from plume.sample.common import vector4_pb2 as _vector4_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RendererCreate(_message.Message):
    __slots__ = ("component", "type")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    type: str
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., type: _Optional[str] = ...) -> None: ...

class RendererDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class RendererUpdate(_message.Message):
    __slots__ = ("component", "enabled", "materials", "local_bounds", "lightmap_index", "lightmap_scale_offset", "realtime_lightmap_index", "realtime_lightmap_scale_offset", "light_probe_usage", "reflection_probe_usage", "probe_anchor", "sorting_layer_id", "sorting_order", "shadow_casting_mode", "receive_shadows", "rendering_layer_mask")
    class Materials(_message.Message):
        __slots__ = ("ids",)
        IDS_FIELD_NUMBER: _ClassVar[int]
        ids: _containers.RepeatedCompositeFieldContainer[_identifiers_pb2.AssetIdentifier]
        def __init__(self, ids: _Optional[_Iterable[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]]] = ...) -> None: ...
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    MATERIALS_FIELD_NUMBER: _ClassVar[int]
    LOCAL_BOUNDS_FIELD_NUMBER: _ClassVar[int]
    LIGHTMAP_INDEX_FIELD_NUMBER: _ClassVar[int]
    LIGHTMAP_SCALE_OFFSET_FIELD_NUMBER: _ClassVar[int]
    REALTIME_LIGHTMAP_INDEX_FIELD_NUMBER: _ClassVar[int]
    REALTIME_LIGHTMAP_SCALE_OFFSET_FIELD_NUMBER: _ClassVar[int]
    LIGHT_PROBE_USAGE_FIELD_NUMBER: _ClassVar[int]
    REFLECTION_PROBE_USAGE_FIELD_NUMBER: _ClassVar[int]
    PROBE_ANCHOR_FIELD_NUMBER: _ClassVar[int]
    SORTING_LAYER_ID_FIELD_NUMBER: _ClassVar[int]
    SORTING_ORDER_FIELD_NUMBER: _ClassVar[int]
    SHADOW_CASTING_MODE_FIELD_NUMBER: _ClassVar[int]
    RECEIVE_SHADOWS_FIELD_NUMBER: _ClassVar[int]
    RENDERING_LAYER_MASK_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    materials: RendererUpdate.Materials
    local_bounds: _bounds_pb2.Bounds
    lightmap_index: int
    lightmap_scale_offset: _vector4_pb2.Vector4
    realtime_lightmap_index: int
    realtime_lightmap_scale_offset: _vector4_pb2.Vector4
    light_probe_usage: _rendering_pb2.LightProbeUsage
    reflection_probe_usage: _rendering_pb2.ReflectionProbeUsage
    probe_anchor: _identifiers_pb2.ComponentIdentifier
    sorting_layer_id: int
    sorting_order: int
    shadow_casting_mode: _rendering_pb2.ShadowCastingMode
    receive_shadows: bool
    rendering_layer_mask: int
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., materials: _Optional[_Union[RendererUpdate.Materials, _Mapping]] = ..., local_bounds: _Optional[_Union[_bounds_pb2.Bounds, _Mapping]] = ..., lightmap_index: _Optional[int] = ..., lightmap_scale_offset: _Optional[_Union[_vector4_pb2.Vector4, _Mapping]] = ..., realtime_lightmap_index: _Optional[int] = ..., realtime_lightmap_scale_offset: _Optional[_Union[_vector4_pb2.Vector4, _Mapping]] = ..., light_probe_usage: _Optional[_Union[_rendering_pb2.LightProbeUsage, str]] = ..., reflection_probe_usage: _Optional[_Union[_rendering_pb2.ReflectionProbeUsage, str]] = ..., probe_anchor: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., sorting_layer_id: _Optional[int] = ..., sorting_order: _Optional[int] = ..., shadow_casting_mode: _Optional[_Union[_rendering_pb2.ShadowCastingMode, str]] = ..., receive_shadows: bool = ..., rendering_layer_mask: _Optional[int] = ...) -> None: ...
