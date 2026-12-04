import pytest

import plume
from plume.sample.record_pb2 import ApplicationInfo, RecordMetadata, SystemInfo
from plume.sample.unity.screen_pb2 import FullScreenMode, ScreenUpdate
from plume.sample.unity.settings.quality_settings_pb2 import (
    QualitySettingsUpdate,
)
from plume.sample.unity.settings.xr_settings_pb2 import (
    TrackingOriginMode,
    XRSettingsUpdate,
)
from plume.sample.unity.time_pb2 import TimeUpdate
from records import frame, write_record

S = 1_000_000_000
METADATA = RecordMetadata(
    name="trial",
    application=ApplicationInfo(
        product_name="Study", unity_version="6000.3.29f1", platform="Android"
    ),
    system=SystemInfo(device_model="Oculus Quest", processor_count=8),
)


def screen(refresh_rate):
    return ScreenUpdate(
        width=1920,
        height=1080,
        refresh_rate=refresh_rate,
        full_screen_mode=FullScreenMode.FULL_SCREEN_MODE_WINDOWED,
    )


XR = XRSettingsUpdate(
    loader="UnityEngine.XR.OpenXR.OpenXRLoader",
    display_refresh_rate=72,
    tracking_origin_mode=TrackingOriginMode.TRACKING_ORIGIN_MODE_FLOOR,
    openxr_extensions=["XR_EXT_eye_gaze_interaction"],
)


@pytest.fixture
def record(tmp_path):
    """Recorded from 0 s with XR, a frame each second: the display switches
    to 90 Hz at 2.5 s and XR stops at 3.5 s."""
    path = tmp_path / "record.plm"
    write_record(
        path,
        [
            [
                (METADATA, None),
                (screen(60), 0),
                (QualitySettingsUpdate(name="High", level=2, v_sync_count=1), 0),
                (XR, 0),
                (
                    frame(
                        1,
                        TimeUpdate(
                            delta_times=[0.016],
                            time_scale=1,
                            fixed_delta_time=0.02,
                            target_frame_rate=-1,
                        ),
                    ),
                    1 * S,
                ),
                (frame(2, TimeUpdate(delta_times=[0.016])), 2 * S),
                (screen(90), int(2.5 * S)),
                (frame(3, TimeUpdate(delta_times=[0.016])), 3 * S),
                (XRSettingsUpdate(), int(3.5 * S)),
                (frame(4, TimeUpdate(delta_times=[0.016])), 4 * S),
            ]
        ],
    )
    return plume.load(path)


def test_setup_describes_the_application_system_and_settings(record):
    setup = record.setup()

    assert setup["ApplicationInfo"]["product_name"] == "Study"
    assert setup["SystemInfo"]["device_model"] == "Oculus Quest"
    assert setup["Screen"]["refresh_rate"] == 60
    assert setup["Screen"]["full_screen_mode"] == "windowed"
    assert setup["QualitySettings"]["v_sync_count"] == 1
    assert setup["XRSettings"]["tracking_origin_mode"] == "floor"
    assert setup["XRSettings"]["openxr_extensions"] == [
        "XR_EXT_eye_gaze_interaction"
    ]


def test_setup_time_has_its_settings_but_not_the_frame_steps(record):
    assert record.setup()["Time"] == pytest.approx(
        {"time_scale": 1, "fixed_delta_time": 0.02, "target_frame_rate": -1}
    )


def test_setup_of_a_time_window_has_the_settings_at_its_start(record):
    setup = record.between(3).setup()

    assert setup["Screen"]["refresh_rate"] == 90
    assert setup["Time"]["time_scale"] == 1
    assert "XRSettings" in setup


def test_setup_once_xr_stopped_has_no_xr_settings(record):
    assert "XRSettings" not in record.between(4).setup()


def test_setup_of_a_later_time_window_seeks_its_keyframe(tmp_path):
    path = tmp_path / "record.plm"
    keyframe = frame(10, TimeUpdate(time_scale=0.5), keyframe=True)
    write_record(
        path,
        [
            [(METADATA, None), (screen(60), 0), (frame(1), 1 * S)],
            [
                (METADATA, None),
                (keyframe, 10 * S),
                (screen(90), 10 * S + 1000),
                (frame(11), 11 * S),
                (frame(12), 12 * S),
            ],
        ],
    )

    setup = plume.load(path).between(11.5).setup()

    assert setup["Screen"]["refresh_rate"] == 90
    assert setup["Time"]["time_scale"] == 0.5
    assert setup["SystemInfo"]["processor_count"] == 8
