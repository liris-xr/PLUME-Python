import math

import pytest

import plume
from plume.sample.unity.input_action_pb2 import (
    ControlSpace,
    InputActionControl,
    InputActionControls,
)
from plume.sample.unity.input_device_pb2 import (
    InputDevice,
    InputDeviceTrackingState,
    XRDeviceCharacteristic,
)
from records import frame, write_record

S = 1_000_000_000
GAZE = "XRI Head/Eye Gaze Position"
KEYBOARD = InputDevice(id=1, connected=True, layout="Keyboard", native=True)
EYES = InputDevice(
    id=5,
    connected=True,
    layout="XRInputV1::EyeTrackingOpenXR",
    base_layouts=["EyeGaze", "OpenXRDevice"],
    native=True,
    interface_name="XRInputV1",
    product="Eye Tracking OpenXR",
    xr_characteristics=[
        XRDeviceCharacteristic.XR_DEVICE_CHARACTERISTIC_EYE_TRACKING,
        XRDeviceCharacteristic.XR_DEVICE_CHARACTERISTIC_TRACKED_DEVICE,
    ],
)
EYES_POSITION = InputActionControl(
    path="/EyeTrackingOpenXR/pose/position",
    binding_index=1,
    part="first",
    device=5,
    space=ControlSpace.CONTROL_SPACE_TRACKING,
)
HEAD_POSITION = InputActionControl(
    path="/XRHMD/centerEyePosition",
    binding_index=2,
    part="second",
    device=7,
    space=ControlSpace.CONTROL_SPACE_TRACKING,
)


def tracking(position):
    return InputDeviceTrackingState(
        device=5, position=position, rotation=position
    )


@pytest.fixture
def record(tmp_path):
    """An eye tracker and a keyboard from the start, recorded again by a
    keyframe at 1 s; the eye tracker loses tracking at 2 s and is removed at
    3 s, when the gaze action falls back to the head."""
    path = tmp_path / "record.plm"
    removed = InputDevice()
    removed.CopyFrom(EYES)
    removed.connected = False
    write_record(
        path,
        [
            [
                (KEYBOARD, 0),
                (EYES, 0),
                (tracking(True), 0),
                (InputActionControls(action=GAZE, controls=[EYES_POSITION, HEAD_POSITION]), 0),
                (InputActionControls(action="Player/Jump"), 0),
                (frame(1, keyframe=True), 1 * S),
                (KEYBOARD, 1 * S + 1000),
                (EYES, 1 * S + 1000),
                (tracking(True), 1 * S + 1000),
                (tracking(False), 2 * S),
                (removed, 3 * S),
                (InputActionControls(action=GAZE, controls=[HEAD_POSITION]), 3 * S),
                (frame(2), 4 * S),
            ]
        ],
    )
    return plume.load(path)


def test_devices_have_one_row_per_connection(record):
    devices = record.devices()

    assert devices.id.tolist() == [1, 5]
    eyes = devices.iloc[1]
    assert (eyes.connected, eyes.disconnected, eyes.native) == (0, 3, True)
    assert eyes.base_layouts == ["EyeGaze", "OpenXRDevice"]
    assert eyes.xr_characteristics == ["eye_tracking", "tracked_device"]
    assert math.isnan(devices.disconnected.iloc[0])


def test_devices_of_a_time_window_are_those_connected_in_it(record):
    assert record.between(3.5).devices().id.tolist() == [1]


def test_bound_controls_change_when_a_device_is_removed(record):
    gaze = record.bound_controls("XRI Head/*")

    assert gaze.time.tolist() == [0, 3]
    first, second = gaze.controls.iloc[0]
    assert (first["device"], first["part"], first["space"]) == (
        5,
        "first",
        "tracking",
    )
    assert [c["path"] for c in gaze.controls.iloc[1]] == [
        "/XRHMD/centerEyePosition"
    ]


def test_bound_controls_of_a_time_window_start_with_those_before(record):
    gaze = record.between(2.5).bound_controls(GAZE)

    assert gaze.time.tolist() == [2.5, 3]
    assert len(gaze.controls.iloc[0]) == 2


def test_tracking_has_one_row_per_change(record):
    states = record.tracking()

    assert states.time.tolist() == [0, 2]
    assert states.position.tolist() == [True, False]
