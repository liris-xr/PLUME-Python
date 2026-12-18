from plume.sample.common import animation_curve_pb2 as _animation_curve_pb2
from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AudioRolloffMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AUDIO_ROLLOFF_MODE_LOGARITHMIC: _ClassVar[AudioRolloffMode]
    AUDIO_ROLLOFF_MODE_UNSPECIFIED: _ClassVar[AudioRolloffMode]
    AUDIO_ROLLOFF_MODE_LINEAR: _ClassVar[AudioRolloffMode]
    AUDIO_ROLLOFF_MODE_CUSTOM: _ClassVar[AudioRolloffMode]

class AudioVelocityUpdateMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AUDIO_VELOCITY_UPDATE_MODE_AUTO: _ClassVar[AudioVelocityUpdateMode]
    AUDIO_VELOCITY_UPDATE_MODE_UNSPECIFIED: _ClassVar[AudioVelocityUpdateMode]
    AUDIO_VELOCITY_UPDATE_MODE_FIXED: _ClassVar[AudioVelocityUpdateMode]
    AUDIO_VELOCITY_UPDATE_MODE_DYNAMIC: _ClassVar[AudioVelocityUpdateMode]
AUDIO_ROLLOFF_MODE_LOGARITHMIC: AudioRolloffMode
AUDIO_ROLLOFF_MODE_UNSPECIFIED: AudioRolloffMode
AUDIO_ROLLOFF_MODE_LINEAR: AudioRolloffMode
AUDIO_ROLLOFF_MODE_CUSTOM: AudioRolloffMode
AUDIO_VELOCITY_UPDATE_MODE_AUTO: AudioVelocityUpdateMode
AUDIO_VELOCITY_UPDATE_MODE_UNSPECIFIED: AudioVelocityUpdateMode
AUDIO_VELOCITY_UPDATE_MODE_FIXED: AudioVelocityUpdateMode
AUDIO_VELOCITY_UPDATE_MODE_DYNAMIC: AudioVelocityUpdateMode

class AudioSourceCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class AudioSourceDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class AudioSourceEvent(_message.Message):
    __slots__ = ("component", "play", "stop", "pause", "un_pause", "play_one_shot", "seek", "play_scheduled", "set_scheduled_start_time", "set_scheduled_end_time")
    class Play(_message.Message):
        __slots__ = ("delay",)
        DELAY_FIELD_NUMBER: _ClassVar[int]
        delay: float
        def __init__(self, delay: _Optional[float] = ...) -> None: ...
    class Stop(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class Pause(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class UnPause(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class PlayOneShot(_message.Message):
        __slots__ = ("clip", "volume_scale")
        CLIP_FIELD_NUMBER: _ClassVar[int]
        VOLUME_SCALE_FIELD_NUMBER: _ClassVar[int]
        clip: _identifiers_pb2.AssetIdentifier
        volume_scale: float
        def __init__(self, clip: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., volume_scale: _Optional[float] = ...) -> None: ...
    class Seek(_message.Message):
        __slots__ = ("time_samples",)
        TIME_SAMPLES_FIELD_NUMBER: _ClassVar[int]
        time_samples: int
        def __init__(self, time_samples: _Optional[int] = ...) -> None: ...
    class PlayScheduled(_message.Message):
        __slots__ = ("dsp_time", "delay")
        DSP_TIME_FIELD_NUMBER: _ClassVar[int]
        DELAY_FIELD_NUMBER: _ClassVar[int]
        dsp_time: float
        delay: float
        def __init__(self, dsp_time: _Optional[float] = ..., delay: _Optional[float] = ...) -> None: ...
    class SetScheduledStartTime(_message.Message):
        __slots__ = ("dsp_time", "delay")
        DSP_TIME_FIELD_NUMBER: _ClassVar[int]
        DELAY_FIELD_NUMBER: _ClassVar[int]
        dsp_time: float
        delay: float
        def __init__(self, dsp_time: _Optional[float] = ..., delay: _Optional[float] = ...) -> None: ...
    class SetScheduledEndTime(_message.Message):
        __slots__ = ("dsp_time", "delay")
        DSP_TIME_FIELD_NUMBER: _ClassVar[int]
        DELAY_FIELD_NUMBER: _ClassVar[int]
        dsp_time: float
        delay: float
        def __init__(self, dsp_time: _Optional[float] = ..., delay: _Optional[float] = ...) -> None: ...
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    PLAY_FIELD_NUMBER: _ClassVar[int]
    STOP_FIELD_NUMBER: _ClassVar[int]
    PAUSE_FIELD_NUMBER: _ClassVar[int]
    UN_PAUSE_FIELD_NUMBER: _ClassVar[int]
    PLAY_ONE_SHOT_FIELD_NUMBER: _ClassVar[int]
    SEEK_FIELD_NUMBER: _ClassVar[int]
    PLAY_SCHEDULED_FIELD_NUMBER: _ClassVar[int]
    SET_SCHEDULED_START_TIME_FIELD_NUMBER: _ClassVar[int]
    SET_SCHEDULED_END_TIME_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    play: AudioSourceEvent.Play
    stop: AudioSourceEvent.Stop
    pause: AudioSourceEvent.Pause
    un_pause: AudioSourceEvent.UnPause
    play_one_shot: AudioSourceEvent.PlayOneShot
    seek: AudioSourceEvent.Seek
    play_scheduled: AudioSourceEvent.PlayScheduled
    set_scheduled_start_time: AudioSourceEvent.SetScheduledStartTime
    set_scheduled_end_time: AudioSourceEvent.SetScheduledEndTime
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., play: _Optional[_Union[AudioSourceEvent.Play, _Mapping]] = ..., stop: _Optional[_Union[AudioSourceEvent.Stop, _Mapping]] = ..., pause: _Optional[_Union[AudioSourceEvent.Pause, _Mapping]] = ..., un_pause: _Optional[_Union[AudioSourceEvent.UnPause, _Mapping]] = ..., play_one_shot: _Optional[_Union[AudioSourceEvent.PlayOneShot, _Mapping]] = ..., seek: _Optional[_Union[AudioSourceEvent.Seek, _Mapping]] = ..., play_scheduled: _Optional[_Union[AudioSourceEvent.PlayScheduled, _Mapping]] = ..., set_scheduled_start_time: _Optional[_Union[AudioSourceEvent.SetScheduledStartTime, _Mapping]] = ..., set_scheduled_end_time: _Optional[_Union[AudioSourceEvent.SetScheduledEndTime, _Mapping]] = ...) -> None: ...

class AudioSourceUpdate(_message.Message):
    __slots__ = ("component", "enabled", "audio_clip", "audio_mixer_group", "is_playing", "play_on_awake", "loop", "mute", "volume", "pitch", "stereo_pan", "priority", "bypass_effects", "bypass_listener_effects", "bypass_reverb_zones", "ignore_listener_volume", "ignore_listener_pause", "spatialize", "spatialize_post_effects", "doppler_level", "velocity_update_mode", "rolloff_mode", "min_distance", "max_distance", "spatial_blend", "reverb_zone_mix", "spread", "volume_rolloff", "time_samples")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    AUDIO_CLIP_FIELD_NUMBER: _ClassVar[int]
    AUDIO_MIXER_GROUP_FIELD_NUMBER: _ClassVar[int]
    IS_PLAYING_FIELD_NUMBER: _ClassVar[int]
    PLAY_ON_AWAKE_FIELD_NUMBER: _ClassVar[int]
    LOOP_FIELD_NUMBER: _ClassVar[int]
    MUTE_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    PITCH_FIELD_NUMBER: _ClassVar[int]
    STEREO_PAN_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    BYPASS_EFFECTS_FIELD_NUMBER: _ClassVar[int]
    BYPASS_LISTENER_EFFECTS_FIELD_NUMBER: _ClassVar[int]
    BYPASS_REVERB_ZONES_FIELD_NUMBER: _ClassVar[int]
    IGNORE_LISTENER_VOLUME_FIELD_NUMBER: _ClassVar[int]
    IGNORE_LISTENER_PAUSE_FIELD_NUMBER: _ClassVar[int]
    SPATIALIZE_FIELD_NUMBER: _ClassVar[int]
    SPATIALIZE_POST_EFFECTS_FIELD_NUMBER: _ClassVar[int]
    DOPPLER_LEVEL_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_UPDATE_MODE_FIELD_NUMBER: _ClassVar[int]
    ROLLOFF_MODE_FIELD_NUMBER: _ClassVar[int]
    MIN_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    MAX_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    SPATIAL_BLEND_FIELD_NUMBER: _ClassVar[int]
    REVERB_ZONE_MIX_FIELD_NUMBER: _ClassVar[int]
    SPREAD_FIELD_NUMBER: _ClassVar[int]
    VOLUME_ROLLOFF_FIELD_NUMBER: _ClassVar[int]
    TIME_SAMPLES_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    audio_clip: _identifiers_pb2.AssetIdentifier
    audio_mixer_group: _identifiers_pb2.AssetIdentifier
    is_playing: bool
    play_on_awake: bool
    loop: bool
    mute: bool
    volume: float
    pitch: float
    stereo_pan: float
    priority: int
    bypass_effects: bool
    bypass_listener_effects: bool
    bypass_reverb_zones: bool
    ignore_listener_volume: bool
    ignore_listener_pause: bool
    spatialize: bool
    spatialize_post_effects: bool
    doppler_level: float
    velocity_update_mode: AudioVelocityUpdateMode
    rolloff_mode: AudioRolloffMode
    min_distance: float
    max_distance: float
    spatial_blend: _animation_curve_pb2.AnimationCurve
    reverb_zone_mix: _animation_curve_pb2.AnimationCurve
    spread: _animation_curve_pb2.AnimationCurve
    volume_rolloff: _animation_curve_pb2.AnimationCurve
    time_samples: int
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., audio_clip: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., audio_mixer_group: _Optional[_Union[_identifiers_pb2.AssetIdentifier, _Mapping]] = ..., is_playing: bool = ..., play_on_awake: bool = ..., loop: bool = ..., mute: bool = ..., volume: _Optional[float] = ..., pitch: _Optional[float] = ..., stereo_pan: _Optional[float] = ..., priority: _Optional[int] = ..., bypass_effects: bool = ..., bypass_listener_effects: bool = ..., bypass_reverb_zones: bool = ..., ignore_listener_volume: bool = ..., ignore_listener_pause: bool = ..., spatialize: bool = ..., spatialize_post_effects: bool = ..., doppler_level: _Optional[float] = ..., velocity_update_mode: _Optional[_Union[AudioVelocityUpdateMode, str]] = ..., rolloff_mode: _Optional[_Union[AudioRolloffMode, str]] = ..., min_distance: _Optional[float] = ..., max_distance: _Optional[float] = ..., spatial_blend: _Optional[_Union[_animation_curve_pb2.AnimationCurve, _Mapping]] = ..., reverb_zone_mix: _Optional[_Union[_animation_curve_pb2.AnimationCurve, _Mapping]] = ..., spread: _Optional[_Union[_animation_curve_pb2.AnimationCurve, _Mapping]] = ..., volume_rolloff: _Optional[_Union[_animation_curve_pb2.AnimationCurve, _Mapping]] = ..., time_samples: _Optional[int] = ...) -> None: ...
