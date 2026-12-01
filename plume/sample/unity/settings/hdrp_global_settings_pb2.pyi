from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class HDRPGlobalSettingsUpdate(_message.Message):
    __slots__ = ("default_volume_profile",)
    DEFAULT_VOLUME_PROFILE_FIELD_NUMBER: _ClassVar[int]
    default_volume_profile: _identifiers_pb2.AssetIdentifier
    def __init__(self, default_volume_profile: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ...) -> None: ...
