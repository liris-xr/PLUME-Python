from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class TimeUpdate(_message.Message):
    __slots__ = ("delta_times", "unscaled_delta_times", "time_scale")
    DELTA_TIMES_FIELD_NUMBER: _ClassVar[int]
    UNSCALED_DELTA_TIMES_FIELD_NUMBER: _ClassVar[int]
    TIME_SCALE_FIELD_NUMBER: _ClassVar[int]
    delta_times: _containers.RepeatedScalarFieldContainer[float]
    unscaled_delta_times: _containers.RepeatedScalarFieldContainer[float]
    time_scale: float
    def __init__(self, delta_times: _Optional[_Iterable[float]] = ..., unscaled_delta_times: _Optional[_Iterable[float]] = ..., time_scale: _Optional[float] = ...) -> None: ...
