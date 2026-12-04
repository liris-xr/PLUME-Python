from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class QualitySettingsUpdate(_message.Message):
    __slots__ = ("name", "render_pipeline_asset", "level", "v_sync_count")
    NAME_FIELD_NUMBER: _ClassVar[int]
    RENDER_PIPELINE_ASSET_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    V_SYNC_COUNT_FIELD_NUMBER: _ClassVar[int]
    name: str
    render_pipeline_asset: _identifiers_pb2.AssetIdentifier
    level: int
    v_sync_count: int
    def __init__(self, name: _Optional[str] = ..., render_pipeline_asset: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., level: _Optional[int] = ..., v_sync_count: _Optional[int] = ...) -> None: ...
