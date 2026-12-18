"""Reading a record of the recorder with input action descriptions, device
update ages, parametric audio and the session context.

tests/data/rework-sample.plm is an excerpt of a 63 s XR Interaction Toolkit
record (OpenXR, simulated eye gaze): its first 2.5 s, then only its samples
other than frames and input actions, to keep it small.
"""

import datetime

import pytest

import plume
from plume.sample.unity.input_action_pb2 import (
    InputActionDescription,
    RawValueLayout,
)

PATH = "tests/data/rework-sample.plm"
GAZE = "XRI Head/Eye Gaze Position"


@pytest.fixture(scope="module")
def record():
    return plume.load(PATH)


def test_metadata_start_time_is_in_the_recording_time_zone(record):
    start_time = record.metadata.start_time
    assert start_time.utcoffset() == datetime.timedelta(hours=1)
    assert start_time.isoformat() == "2026-12-18T17:58:33.249148+01:00"


def test_inputs_are_named_by_the_actions_declared_once(record):
    descriptions = [s for _, s in record.samples(InputActionDescription)]
    inputs = record.inputs()

    assert len(descriptions) == 44
    assert len({d.id for d in descriptions}) == 44
    assert len(inputs) == 3922
    assert inputs.action.nunique() == 14
    assert inputs.binding_paths.map(len).gt(0).all()
    head = inputs[inputs.action == "XRI Head/Position"].iloc[0]
    assert head.type == "value"
    assert head.binding_paths[0] == "<XRHMD>/centerEyePosition"


def test_raw_values_are_decoded_with_the_layout_they_refer_to(record):
    layouts = [s for _, s in record.samples(RawValueLayout)]
    poses = record.inputs("XRI Head/Eye Gaze Tracking State")

    assert [(layout.id, layout.type) for layout in layouts] == [
        (1, "UnityEngine.InputSystem.XR.PoseState")
    ]
    pose = record.inputs("EyeGazeHandle").value.iloc[0]
    assert {"position.x", "rotation.w", "isTracked"} <= pose.keys()
    assert len(poses) == 1


def test_gaze_reported_again_has_the_age_of_its_device_update(record):
    gaze = record.inputs(GAZE)

    assert len(gaze) == 341
    assert set(gaze.phase) == {"performed"}
    assert (gaze.device_update_age > 0).sum() == 171
    assert (gaze.device_update_age >= 0).all()


def test_session_state_changes(record):
    states = record.states("SessionState")

    assert list(states.time.round(3)) == [0.0, 0.58, 27.582, 29.008]
    assert list(states.application_focused) == [True, False, True, False]
    assert states.xr_focused.all() and states.user_present.all()


def test_session_events(record):
    frame_stats = record.events("FrameStats")
    haptics = record.events("HapticImpulse")

    assert len(frame_stats) == 62
    assert (frame_stats.frame_time_max >= frame_stats.frame_time_mean).all()
    assert len(haptics) == 23
    assert haptics.iloc[0][["device", "amplitude"]].tolist() == [28, 0.25]
    assert record.events("XRPerformanceNotification").empty


def test_setup_gives_the_session_context(record):
    setup = record.setup()

    assert setup["SystemInfo"]["locale"] == "fr-FR"
    assert setup["InputSystemSettings"] == {
        "update_mode": "dynamic_update",
        "background_behavior": "ignore_focus",
        "polling_frequency": 60.0,
    }
    assert setup["Screen"]["window_width"] == 1100
    assert setup["AudioSettings"]["sample_rate"] == 48000
    assert "boundary_points" in setup["XRSettings"]
    volumes = record.states("AudioListenerGlobal").volume
    assert volumes.tolist()[:2] == [1.0, 0.5]
