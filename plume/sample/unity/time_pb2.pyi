from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class TimeUpdate(_message.Message):
    __slots__ = ("delta_times", "unscaled_delta_times", "time_scale", "fixed_delta_time", "target_frame_rate")
    DELTA_TIMES_FIELD_NUMBER: _ClassVar[int]
    UNSCALED_DELTA_TIMES_FIELD_NUMBER: _ClassVar[int]
    TIME_SCALE_FIELD_NUMBER: _ClassVar[int]
    FIXED_DELTA_TIME_FIELD_NUMBER: _ClassVar[int]
    TARGET_FRAME_RATE_FIELD_NUMBER: _ClassVar[int]
    delta_times: _containers.RepeatedScalarFieldContainer[float]
    unscaled_delta_times: _containers.RepeatedScalarFieldContainer[float]
    time_scale: float
    fixed_delta_time: float
    target_frame_rate: int
    def __init__(self, delta_times: _Optional[_Iterable[float]] = ..., unscaled_delta_times: _Optional[_Iterable[float]] = ..., time_scale: _Optional[float] = ..., fixed_delta_time: _Optional[float] = ..., target_frame_rate: _Optional[int] = ...) -> None: ...
