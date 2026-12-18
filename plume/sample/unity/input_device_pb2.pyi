from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class XRDeviceCharacteristic(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    XR_DEVICE_CHARACTERISTIC_NONE: _ClassVar[XRDeviceCharacteristic]
    XR_DEVICE_CHARACTERISTIC_HEAD_MOUNTED: _ClassVar[XRDeviceCharacteristic]
    XR_DEVICE_CHARACTERISTIC_CAMERA: _ClassVar[XRDeviceCharacteristic]
    XR_DEVICE_CHARACTERISTIC_HELD_IN_HAND: _ClassVar[XRDeviceCharacteristic]
    XR_DEVICE_CHARACTERISTIC_HAND_TRACKING: _ClassVar[XRDeviceCharacteristic]
    XR_DEVICE_CHARACTERISTIC_EYE_TRACKING: _ClassVar[XRDeviceCharacteristic]
    XR_DEVICE_CHARACTERISTIC_TRACKED_DEVICE: _ClassVar[XRDeviceCharacteristic]
    XR_DEVICE_CHARACTERISTIC_CONTROLLER: _ClassVar[XRDeviceCharacteristic]
    XR_DEVICE_CHARACTERISTIC_TRACKING_REFERENCE: _ClassVar[XRDeviceCharacteristic]
    XR_DEVICE_CHARACTERISTIC_LEFT: _ClassVar[XRDeviceCharacteristic]
    XR_DEVICE_CHARACTERISTIC_RIGHT: _ClassVar[XRDeviceCharacteristic]
    XR_DEVICE_CHARACTERISTIC_SIMULATED_6DOF: _ClassVar[XRDeviceCharacteristic]
XR_DEVICE_CHARACTERISTIC_NONE: XRDeviceCharacteristic
XR_DEVICE_CHARACTERISTIC_HEAD_MOUNTED: XRDeviceCharacteristic
XR_DEVICE_CHARACTERISTIC_CAMERA: XRDeviceCharacteristic
XR_DEVICE_CHARACTERISTIC_HELD_IN_HAND: XRDeviceCharacteristic
XR_DEVICE_CHARACTERISTIC_HAND_TRACKING: XRDeviceCharacteristic
XR_DEVICE_CHARACTERISTIC_EYE_TRACKING: XRDeviceCharacteristic
XR_DEVICE_CHARACTERISTIC_TRACKED_DEVICE: XRDeviceCharacteristic
XR_DEVICE_CHARACTERISTIC_CONTROLLER: XRDeviceCharacteristic
XR_DEVICE_CHARACTERISTIC_TRACKING_REFERENCE: XRDeviceCharacteristic
XR_DEVICE_CHARACTERISTIC_LEFT: XRDeviceCharacteristic
XR_DEVICE_CHARACTERISTIC_RIGHT: XRDeviceCharacteristic
XR_DEVICE_CHARACTERISTIC_SIMULATED_6DOF: XRDeviceCharacteristic

class InputDevice(_message.Message):
    __slots__ = ("id", "connected", "layout", "base_layouts", "native", "interface_name", "product", "manufacturer", "version", "usages", "xr_characteristics")
    ID_FIELD_NUMBER: _ClassVar[int]
    CONNECTED_FIELD_NUMBER: _ClassVar[int]
    LAYOUT_FIELD_NUMBER: _ClassVar[int]
    BASE_LAYOUTS_FIELD_NUMBER: _ClassVar[int]
    NATIVE_FIELD_NUMBER: _ClassVar[int]
    INTERFACE_NAME_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    MANUFACTURER_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    USAGES_FIELD_NUMBER: _ClassVar[int]
    XR_CHARACTERISTICS_FIELD_NUMBER: _ClassVar[int]
    id: int
    connected: bool
    layout: str
    base_layouts: _containers.RepeatedScalarFieldContainer[str]
    native: bool
    interface_name: str
    product: str
    manufacturer: str
    version: str
    usages: _containers.RepeatedScalarFieldContainer[str]
    xr_characteristics: _containers.RepeatedScalarFieldContainer[XRDeviceCharacteristic]
    def __init__(self, id: _Optional[int] = ..., connected: bool = ..., layout: _Optional[str] = ..., base_layouts: _Optional[_Iterable[str]] = ..., native: bool = ..., interface_name: _Optional[str] = ..., product: _Optional[str] = ..., manufacturer: _Optional[str] = ..., version: _Optional[str] = ..., usages: _Optional[_Iterable[str]] = ..., xr_characteristics: _Optional[_Iterable[_Union[XRDeviceCharacteristic, str]]] = ...) -> None: ...

class InputDeviceTrackingState(_message.Message):
    __slots__ = ("device", "position", "rotation")
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    ROTATION_FIELD_NUMBER: _ClassVar[int]
    device: int
    position: bool
    rotation: bool
    def __init__(self, device: _Optional[int] = ..., position: bool = ..., rotation: bool = ...) -> None: ...

class HapticImpulse(_message.Message):
    __slots__ = ("device", "channel", "amplitude", "duration")
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    AMPLITUDE_FIELD_NUMBER: _ClassVar[int]
    DURATION_FIELD_NUMBER: _ClassVar[int]
    device: int
    channel: int
    amplitude: float
    duration: float
    def __init__(self, device: _Optional[int] = ..., channel: _Optional[int] = ..., amplitude: _Optional[float] = ..., duration: _Optional[float] = ...) -> None: ...
