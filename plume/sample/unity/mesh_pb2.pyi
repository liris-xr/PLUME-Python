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
    __slots__ = ("mesh", "vertices", "normals", "tangents", "colors", "uvs", "sub_meshes", "bounds")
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
    MESH_FIELD_NUMBER: _ClassVar[int]
    VERTICES_FIELD_NUMBER: _ClassVar[int]
    NORMALS_FIELD_NUMBER: _ClassVar[int]
    TANGENTS_FIELD_NUMBER: _ClassVar[int]
    COLORS_FIELD_NUMBER: _ClassVar[int]
    UVS_FIELD_NUMBER: _ClassVar[int]
    SUB_MESHES_FIELD_NUMBER: _ClassVar[int]
    BOUNDS_FIELD_NUMBER: _ClassVar[int]
    mesh: _identifiers_pb2.AssetIdentifier
    vertices: _containers.RepeatedScalarFieldContainer[float]
    normals: _containers.RepeatedScalarFieldContainer[float]
    tangents: _containers.RepeatedScalarFieldContainer[float]
    colors: _containers.RepeatedScalarFieldContainer[float]
    uvs: _containers.RepeatedCompositeFieldContainer[MeshUpdate.UVChannel]
    sub_meshes: _containers.RepeatedCompositeFieldContainer[MeshUpdate.SubMesh]
    bounds: _bounds_pb2.Bounds
    def __init__(self, mesh: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., vertices: _Optional[_Iterable[float]] = ..., normals: _Optional[_Iterable[float]] = ..., tangents: _Optional[_Iterable[float]] = ..., colors: _Optional[_Iterable[float]] = ..., uvs: _Optional[_Iterable[_Union[MeshUpdate.UVChannel, _Mapping]]] = ..., sub_meshes: _Optional[_Iterable[_Union[MeshUpdate.SubMesh, _Mapping]]] = ..., bounds: _Optional[_Union[_bounds_pb2.Bounds, _Mapping]] = ...) -> None: ...
