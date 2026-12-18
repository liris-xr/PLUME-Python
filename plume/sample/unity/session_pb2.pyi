from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class BatteryStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BATTERY_STATUS_UNKNOWN: _ClassVar[BatteryStatus]
    BATTERY_STATUS_CHARGING: _ClassVar[BatteryStatus]
    BATTERY_STATUS_DISCHARGING: _ClassVar[BatteryStatus]
    BATTERY_STATUS_NOT_CHARGING: _ClassVar[BatteryStatus]
    BATTERY_STATUS_FULL: _ClassVar[BatteryStatus]

class XRPerformanceDomain(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    XR_PERFORMANCE_DOMAIN_UNSPECIFIED: _ClassVar[XRPerformanceDomain]
    XR_PERFORMANCE_DOMAIN_CPU: _ClassVar[XRPerformanceDomain]
    XR_PERFORMANCE_DOMAIN_GPU: _ClassVar[XRPerformanceDomain]

class XRPerformanceSubDomain(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    XR_PERFORMANCE_SUB_DOMAIN_UNSPECIFIED: _ClassVar[XRPerformanceSubDomain]
    XR_PERFORMANCE_SUB_DOMAIN_COMPOSITING: _ClassVar[XRPerformanceSubDomain]
    XR_PERFORMANCE_SUB_DOMAIN_RENDERING: _ClassVar[XRPerformanceSubDomain]
    XR_PERFORMANCE_SUB_DOMAIN_THERMAL: _ClassVar[XRPerformanceSubDomain]

class XRPerformanceLevel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    XR_PERFORMANCE_LEVEL_NORMAL: _ClassVar[XRPerformanceLevel]
    XR_PERFORMANCE_LEVEL_WARNING: _ClassVar[XRPerformanceLevel]
    XR_PERFORMANCE_LEVEL_IMPAIRED: _ClassVar[XRPerformanceLevel]
BATTERY_STATUS_UNKNOWN: BatteryStatus
BATTERY_STATUS_CHARGING: BatteryStatus
BATTERY_STATUS_DISCHARGING: BatteryStatus
BATTERY_STATUS_NOT_CHARGING: BatteryStatus
BATTERY_STATUS_FULL: BatteryStatus
XR_PERFORMANCE_DOMAIN_UNSPECIFIED: XRPerformanceDomain
XR_PERFORMANCE_DOMAIN_CPU: XRPerformanceDomain
XR_PERFORMANCE_DOMAIN_GPU: XRPerformanceDomain
XR_PERFORMANCE_SUB_DOMAIN_UNSPECIFIED: XRPerformanceSubDomain
XR_PERFORMANCE_SUB_DOMAIN_COMPOSITING: XRPerformanceSubDomain
XR_PERFORMANCE_SUB_DOMAIN_RENDERING: XRPerformanceSubDomain
XR_PERFORMANCE_SUB_DOMAIN_THERMAL: XRPerformanceSubDomain
XR_PERFORMANCE_LEVEL_NORMAL: XRPerformanceLevel
XR_PERFORMANCE_LEVEL_WARNING: XRPerformanceLevel
XR_PERFORMANCE_LEVEL_IMPAIRED: XRPerformanceLevel

class SessionStateUpdate(_message.Message):
    __slots__ = ("application_focused", "xr_focused", "user_present")
    APPLICATION_FOCUSED_FIELD_NUMBER: _ClassVar[int]
    XR_FOCUSED_FIELD_NUMBER: _ClassVar[int]
    USER_PRESENT_FIELD_NUMBER: _ClassVar[int]
    application_focused: bool
    xr_focused: bool
    user_present: bool
    def __init__(self, application_focused: bool = ..., xr_focused: bool = ..., user_present: bool = ...) -> None: ...

class FrameStats(_message.Message):
    __slots__ = ("frame_time_mean", "frame_time_max", "cpu_time_mean", "cpu_time_max", "gpu_time_mean", "gpu_time_max", "recorder_time_mean", "recorder_time_max")
    FRAME_TIME_MEAN_FIELD_NUMBER: _ClassVar[int]
    FRAME_TIME_MAX_FIELD_NUMBER: _ClassVar[int]
    CPU_TIME_MEAN_FIELD_NUMBER: _ClassVar[int]
    CPU_TIME_MAX_FIELD_NUMBER: _ClassVar[int]
    GPU_TIME_MEAN_FIELD_NUMBER: _ClassVar[int]
    GPU_TIME_MAX_FIELD_NUMBER: _ClassVar[int]
    RECORDER_TIME_MEAN_FIELD_NUMBER: _ClassVar[int]
    RECORDER_TIME_MAX_FIELD_NUMBER: _ClassVar[int]
    frame_time_mean: int
    frame_time_max: int
    cpu_time_mean: int
    cpu_time_max: int
    gpu_time_mean: int
    gpu_time_max: int
    recorder_time_mean: int
    recorder_time_max: int
    def __init__(self, frame_time_mean: _Optional[int] = ..., frame_time_max: _Optional[int] = ..., cpu_time_mean: _Optional[int] = ..., cpu_time_max: _Optional[int] = ..., gpu_time_mean: _Optional[int] = ..., gpu_time_max: _Optional[int] = ..., recorder_time_mean: _Optional[int] = ..., recorder_time_max: _Optional[int] = ...) -> None: ...

class BatteryUpdate(_message.Message):
    __slots__ = ("level", "status")
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    level: int
    status: BatteryStatus
    def __init__(self, level: _Optional[int] = ..., status: _Optional[_Union[BatteryStatus, str]] = ...) -> None: ...

class XRPerformanceNotification(_message.Message):
    __slots__ = ("domain", "sub_domain", "level")
    DOMAIN_FIELD_NUMBER: _ClassVar[int]
    SUB_DOMAIN_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    domain: XRPerformanceDomain
    sub_domain: XRPerformanceSubDomain
    level: XRPerformanceLevel
    def __init__(self, domain: _Optional[_Union[XRPerformanceDomain, str]] = ..., sub_domain: _Optional[_Union[XRPerformanceSubDomain, str]] = ..., level: _Optional[_Union[XRPerformanceLevel, str]] = ...) -> None: ...
