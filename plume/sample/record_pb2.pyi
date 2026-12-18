from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RecorderVersion(_message.Message):
    __slots__ = ("name", "major", "minor", "patch")
    NAME_FIELD_NUMBER: _ClassVar[int]
    MAJOR_FIELD_NUMBER: _ClassVar[int]
    MINOR_FIELD_NUMBER: _ClassVar[int]
    PATCH_FIELD_NUMBER: _ClassVar[int]
    name: str
    major: str
    minor: str
    patch: str
    def __init__(self, name: _Optional[str] = ..., major: _Optional[str] = ..., minor: _Optional[str] = ..., patch: _Optional[str] = ...) -> None: ...

class RecordMetadata(_message.Message):
    __slots__ = ("recorder_version", "start_time", "name", "extra_metadata", "application", "system", "utc_offset")
    RECORDER_VERSION_FIELD_NUMBER: _ClassVar[int]
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EXTRA_METADATA_FIELD_NUMBER: _ClassVar[int]
    APPLICATION_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_FIELD_NUMBER: _ClassVar[int]
    UTC_OFFSET_FIELD_NUMBER: _ClassVar[int]
    recorder_version: RecorderVersion
    start_time: _timestamp_pb2.Timestamp
    name: str
    extra_metadata: str
    application: ApplicationInfo
    system: SystemInfo
    utc_offset: int
    def __init__(self, recorder_version: _Optional[_Union[RecorderVersion, _Mapping]] = ..., start_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., name: _Optional[str] = ..., extra_metadata: _Optional[str] = ..., application: _Optional[_Union[ApplicationInfo, _Mapping]] = ..., system: _Optional[_Union[SystemInfo, _Mapping]] = ..., utc_offset: _Optional[int] = ...) -> None: ...

class ApplicationInfo(_message.Message):
    __slots__ = ("product_name", "version", "unity_version", "platform", "scripting_backend", "input_test_framework")
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    UNITY_VERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    SCRIPTING_BACKEND_FIELD_NUMBER: _ClassVar[int]
    INPUT_TEST_FRAMEWORK_FIELD_NUMBER: _ClassVar[int]
    product_name: str
    version: str
    unity_version: str
    platform: str
    scripting_backend: str
    input_test_framework: bool
    def __init__(self, product_name: _Optional[str] = ..., version: _Optional[str] = ..., unity_version: _Optional[str] = ..., platform: _Optional[str] = ..., scripting_backend: _Optional[str] = ..., input_test_framework: bool = ...) -> None: ...

class SystemInfo(_message.Message):
    __slots__ = ("operating_system", "device_model", "processor_type", "processor_count", "processor_frequency", "system_memory_size", "graphics_device_name", "graphics_device_vendor", "graphics_device_type", "graphics_device_version", "graphics_memory_size", "locale")
    OPERATING_SYSTEM_FIELD_NUMBER: _ClassVar[int]
    DEVICE_MODEL_FIELD_NUMBER: _ClassVar[int]
    PROCESSOR_TYPE_FIELD_NUMBER: _ClassVar[int]
    PROCESSOR_COUNT_FIELD_NUMBER: _ClassVar[int]
    PROCESSOR_FREQUENCY_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_MEMORY_SIZE_FIELD_NUMBER: _ClassVar[int]
    GRAPHICS_DEVICE_NAME_FIELD_NUMBER: _ClassVar[int]
    GRAPHICS_DEVICE_VENDOR_FIELD_NUMBER: _ClassVar[int]
    GRAPHICS_DEVICE_TYPE_FIELD_NUMBER: _ClassVar[int]
    GRAPHICS_DEVICE_VERSION_FIELD_NUMBER: _ClassVar[int]
    GRAPHICS_MEMORY_SIZE_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    operating_system: str
    device_model: str
    processor_type: str
    processor_count: int
    processor_frequency: int
    system_memory_size: int
    graphics_device_name: str
    graphics_device_vendor: str
    graphics_device_type: str
    graphics_device_version: str
    graphics_memory_size: int
    locale: str
    def __init__(self, operating_system: _Optional[str] = ..., device_model: _Optional[str] = ..., processor_type: _Optional[str] = ..., processor_count: _Optional[int] = ..., processor_frequency: _Optional[int] = ..., system_memory_size: _Optional[int] = ..., graphics_device_name: _Optional[str] = ..., graphics_device_vendor: _Optional[str] = ..., graphics_device_type: _Optional[str] = ..., graphics_device_version: _Optional[str] = ..., graphics_memory_size: _Optional[int] = ..., locale: _Optional[str] = ...) -> None: ...

class RecordMetrics(_message.Message):
    __slots__ = ("is_sequential", "duration", "keyframes")
    IS_SEQUENTIAL_FIELD_NUMBER: _ClassVar[int]
    DURATION_FIELD_NUMBER: _ClassVar[int]
    KEYFRAMES_FIELD_NUMBER: _ClassVar[int]
    is_sequential: bool
    duration: int
    keyframes: _containers.RepeatedCompositeFieldContainer[Keyframe]
    def __init__(self, is_sequential: bool = ..., duration: _Optional[int] = ..., keyframes: _Optional[_Iterable[_Union[Keyframe, _Mapping]]] = ...) -> None: ...

class Keyframe(_message.Message):
    __slots__ = ("timestamp", "frame_number", "offset")
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    FRAME_NUMBER_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    timestamp: int
    frame_number: int
    offset: int
    def __init__(self, timestamp: _Optional[int] = ..., frame_number: _Optional[int] = ..., offset: _Optional[int] = ...) -> None: ...
