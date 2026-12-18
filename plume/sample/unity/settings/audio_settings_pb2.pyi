from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SpeakerMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SPEAKER_MODE_MONO: _ClassVar[SpeakerMode]
    SPEAKER_MODE_UNSPECIFIED: _ClassVar[SpeakerMode]
    SPEAKER_MODE_STEREO: _ClassVar[SpeakerMode]
    SPEAKER_MODE_QUAD: _ClassVar[SpeakerMode]
    SPEAKER_MODE_SURROUND: _ClassVar[SpeakerMode]
    SPEAKER_MODE_SURROUND_5POINT1: _ClassVar[SpeakerMode]
    SPEAKER_MODE_SURROUND_7POINT1: _ClassVar[SpeakerMode]
    SPEAKER_MODE_PROLOGIC: _ClassVar[SpeakerMode]
SPEAKER_MODE_MONO: SpeakerMode
SPEAKER_MODE_UNSPECIFIED: SpeakerMode
SPEAKER_MODE_STEREO: SpeakerMode
SPEAKER_MODE_QUAD: SpeakerMode
SPEAKER_MODE_SURROUND: SpeakerMode
SPEAKER_MODE_SURROUND_5POINT1: SpeakerMode
SPEAKER_MODE_SURROUND_7POINT1: SpeakerMode
SPEAKER_MODE_PROLOGIC: SpeakerMode

class AudioSettingsUpdate(_message.Message):
    __slots__ = ("speaker_mode", "sample_rate", "dsp_buffer_size", "real_voice_count", "virtual_voice_count", "spatializer_plugin_name", "doppler_factor", "rolloff_scale")
    SPEAKER_MODE_FIELD_NUMBER: _ClassVar[int]
    SAMPLE_RATE_FIELD_NUMBER: _ClassVar[int]
    DSP_BUFFER_SIZE_FIELD_NUMBER: _ClassVar[int]
    REAL_VOICE_COUNT_FIELD_NUMBER: _ClassVar[int]
    VIRTUAL_VOICE_COUNT_FIELD_NUMBER: _ClassVar[int]
    SPATIALIZER_PLUGIN_NAME_FIELD_NUMBER: _ClassVar[int]
    DOPPLER_FACTOR_FIELD_NUMBER: _ClassVar[int]
    ROLLOFF_SCALE_FIELD_NUMBER: _ClassVar[int]
    speaker_mode: SpeakerMode
    sample_rate: int
    dsp_buffer_size: int
    real_voice_count: int
    virtual_voice_count: int
    spatializer_plugin_name: str
    doppler_factor: float
    rolloff_scale: float
    def __init__(self, speaker_mode: _Optional[_Union[SpeakerMode, str]] = ..., sample_rate: _Optional[int] = ..., dsp_buffer_size: _Optional[int] = ..., real_voice_count: _Optional[int] = ..., virtual_voice_count: _Optional[int] = ..., spatializer_plugin_name: _Optional[str] = ..., doppler_factor: _Optional[float] = ..., rolloff_scale: _Optional[float] = ...) -> None: ...
