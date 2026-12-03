from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.common import bounds_pb2 as _bounds_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MeshCreate(_message.Message):
    __slots__ = ("mesh", "source")
    MESH_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    mesh: _identifiers_pb2.AssetIdentifier
    source: _identifiers_pb2.AssetIdentifier
    def __init__(self, mesh: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., source: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ...) -> None: ...

class MeshDestroy(_message.Message):
    __slots__ = ("mesh",)
    MESH_FIELD_NUMBER: _ClassVar[int]
    mesh: _identifiers_pb2.AssetIdentifier
    def __init__(self, mesh: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ...) -> None: ...

class MeshUpdate(_message.Message):
    __slots__ = ("mesh", "vertices", "normals", "tangents", "colors", "uvs", "sub_meshes", "bounds", "bones_per_vertex", "bone_indices", "bone_weights", "bind_poses", "blend_shapes", "unchanged_fields")
    class UVChannel(_message.Message):
        __slots__ = ("channel", "dimension", "values")
        CHANNEL_FIELD_NUMBER: _ClassVar[int]
        DIMENSION_FIELD_NUMBER: _ClassVar[int]
        VALUES_FIELD_NUMBER: _ClassVar[int]
        channel: int
        dimension: int
        values: _containers.RepeatedScalarFieldContainer[float]
        def __init__(self, channel: _Optional[int] = ..., dimension: _Optional[int] = ..., values: _Optional[_Iterable[float]] = ...) -> None: ...
    class SubMesh(_message.Message):
        __slots__ = ("topology", "indices")
        TOPOLOGY_FIELD_NUMBER: _ClassVar[int]
        INDICES_FIELD_NUMBER: _ClassVar[int]
        topology: int
        indices: _containers.RepeatedScalarFieldContainer[int]
        def __init__(self, topology: _Optional[int] = ..., indices: _Optional[_Iterable[int]] = ...) -> None: ...
    class BlendShape(_message.Message):
        __slots__ = ("name", "frames")
        class Frame(_message.Message):
            __slots__ = ("weight", "indices", "delta_vertices", "delta_normals", "delta_tangents")
            WEIGHT_FIELD_NUMBER: _ClassVar[int]
            INDICES_FIELD_NUMBER: _ClassVar[int]
            DELTA_VERTICES_FIELD_NUMBER: _ClassVar[int]
            DELTA_NORMALS_FIELD_NUMBER: _ClassVar[int]
            DELTA_TANGENTS_FIELD_NUMBER: _ClassVar[int]
            weight: float
            indices: _containers.RepeatedScalarFieldContainer[int]
            delta_vertices: _containers.RepeatedScalarFieldContainer[float]
            delta_normals: _containers.RepeatedScalarFieldContainer[float]
            delta_tangents: _containers.RepeatedScalarFieldContainer[float]
            def __init__(self, weight: _Optional[float] = ..., indices: _Optional[_Iterable[int]] = ..., delta_vertices: _Optional[_Iterable[float]] = ..., delta_normals: _Optional[_Iterable[float]] = ..., delta_tangents: _Optional[_Iterable[float]] = ...) -> None: ...
        NAME_FIELD_NUMBER: _ClassVar[int]
        FRAMES_FIELD_NUMBER: _ClassVar[int]
        name: str
        frames: _containers.RepeatedCompositeFieldContainer[MeshUpdate.BlendShape.Frame]
        def __init__(self, name: _Optional[str] = ..., frames: _Optional[_Iterable[_Union[MeshUpdate.BlendShape.Frame, _Mapping]]] = ...) -> None: ...
    MESH_FIELD_NUMBER: _ClassVar[int]
    VERTICES_FIELD_NUMBER: _ClassVar[int]
    NORMALS_FIELD_NUMBER: _ClassVar[int]
    TANGENTS_FIELD_NUMBER: _ClassVar[int]
    COLORS_FIELD_NUMBER: _ClassVar[int]
    UVS_FIELD_NUMBER: _ClassVar[int]
    SUB_MESHES_FIELD_NUMBER: _ClassVar[int]
    BOUNDS_FIELD_NUMBER: _ClassVar[int]
    BONES_PER_VERTEX_FIELD_NUMBER: _ClassVar[int]
    BONE_INDICES_FIELD_NUMBER: _ClassVar[int]
    BONE_WEIGHTS_FIELD_NUMBER: _ClassVar[int]
    BIND_POSES_FIELD_NUMBER: _ClassVar[int]
    BLEND_SHAPES_FIELD_NUMBER: _ClassVar[int]
    UNCHANGED_FIELDS_FIELD_NUMBER: _ClassVar[int]
    mesh: _identifiers_pb2.AssetIdentifier
    vertices: _containers.RepeatedScalarFieldContainer[float]
    normals: _containers.RepeatedScalarFieldContainer[float]
    tangents: _containers.RepeatedScalarFieldContainer[float]
    colors: _containers.RepeatedScalarFieldContainer[float]
    uvs: _containers.RepeatedCompositeFieldContainer[MeshUpdate.UVChannel]
    sub_meshes: _containers.RepeatedCompositeFieldContainer[MeshUpdate.SubMesh]
    bounds: _bounds_pb2.Bounds
    bones_per_vertex: _containers.RepeatedScalarFieldContainer[int]
    bone_indices: _containers.RepeatedScalarFieldContainer[int]
    bone_weights: _containers.RepeatedScalarFieldContainer[float]
    bind_poses: _containers.RepeatedScalarFieldContainer[float]
    blend_shapes: _containers.RepeatedCompositeFieldContainer[MeshUpdate.BlendShape]
    unchanged_fields: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, mesh: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., vertices: _Optional[_Iterable[float]] = ..., normals: _Optional[_Iterable[float]] = ..., tangents: _Optional[_Iterable[float]] = ..., colors: _Optional[_Iterable[float]] = ..., uvs: _Optional[_Iterable[_Union[MeshUpdate.UVChannel, _Mapping]]] = ..., sub_meshes: _Optional[_Iterable[_Union[MeshUpdate.SubMesh, _Mapping]]] = ..., bounds: _Optional[_Union[_bounds_pb2.Bounds, _Mapping]] = ..., bones_per_vertex: _Optional[_Iterable[int]] = ..., bone_indices: _Optional[_Iterable[int]] = ..., bone_weights: _Optional[_Iterable[float]] = ..., bind_poses: _Optional[_Iterable[float]] = ..., blend_shapes: _Optional[_Iterable[_Union[MeshUpdate.BlendShape, _Mapping]]] = ..., unchanged_fields: _Optional[_Iterable[int]] = ...) -> None: ...
