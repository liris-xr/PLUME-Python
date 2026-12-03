from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GameObjectIdentifier(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: int
    def __init__(self, id: _Optional[int] = ...) -> None: ...

class ComponentIdentifier(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: int
    def __init__(self, id: _Optional[int] = ...) -> None: ...

class AssetIdentifier(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: int
    def __init__(self, id: _Optional[int] = ...) -> None: ...

class GameObjectDeclaration(_message.Message):
    __slots__ = ("id", "guid", "transform_guid")
    ID_FIELD_NUMBER: _ClassVar[int]
    GUID_FIELD_NUMBER: _ClassVar[int]
    TRANSFORM_GUID_FIELD_NUMBER: _ClassVar[int]
    id: int
    guid: str
    transform_guid: str
    def __init__(self, id: _Optional[int] = ..., guid: _Optional[str] = ..., transform_guid: _Optional[str] = ...) -> None: ...

class ComponentDeclaration(_message.Message):
    __slots__ = ("id", "guid", "game_object")
    ID_FIELD_NUMBER: _ClassVar[int]
    GUID_FIELD_NUMBER: _ClassVar[int]
    GAME_OBJECT_FIELD_NUMBER: _ClassVar[int]
    id: int
    guid: str
    game_object: GameObjectIdentifier
    def __init__(self, id: _Optional[int] = ..., guid: _Optional[str] = ..., game_object: _Optional[_Union[GameObjectIdentifier, _Mapping]] = ...) -> None: ...

class AssetDeclaration(_message.Message):
    __slots__ = ("id", "guid", "asset_bundle_path", "local_file_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    GUID_FIELD_NUMBER: _ClassVar[int]
    ASSET_BUNDLE_PATH_FIELD_NUMBER: _ClassVar[int]
    LOCAL_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    id: int
    guid: str
    asset_bundle_path: str
    local_file_id: int
    def __init__(self, id: _Optional[int] = ..., guid: _Optional[str] = ..., asset_bundle_path: _Optional[str] = ..., local_file_id: _Optional[int] = ...) -> None: ...

class AssetDataReference(_message.Message):
    __slots__ = ("asset", "time")
    ASSET_FIELD_NUMBER: _ClassVar[int]
    TIME_FIELD_NUMBER: _ClassVar[int]
    asset: AssetIdentifier
    time: int
    def __init__(self, asset: _Optional[_Union[AssetIdentifier, _Mapping]] = ..., time: _Optional[int] = ...) -> None: ...

class SceneIdentifier(_message.Message):
    __slots__ = ("guid", "name", "asset_bundle_path", "runtime_id")
    GUID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ASSET_BUNDLE_PATH_FIELD_NUMBER: _ClassVar[int]
    RUNTIME_ID_FIELD_NUMBER: _ClassVar[int]
    guid: str
    name: str
    asset_bundle_path: str
    runtime_id: int
    def __init__(self, guid: _Optional[str] = ..., name: _Optional[str] = ..., asset_bundle_path: _Optional[str] = ..., runtime_id: _Optional[int] = ...) -> None: ...
