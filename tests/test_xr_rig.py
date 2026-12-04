from uuid import UUID

import plume
from plume.sample.unity.xr.tracked_pose_driver_pb2 import (
    InputBindingPaths,
    TrackedPoseDriverCreate,
    TrackedPoseDriverUpdate,
    TrackingType,
)
from plume.sample.unity.xr.xr_origin_pb2 import (
    RequestedTrackingOriginMode,
    XROriginCreate,
    XROriginUpdate,
)
from records import component, created, frame, game_object, guid, write_record

S = 1_000_000_000
ORIGIN = component(1, game_object_index=1)
CAMERA = component(2, game_object_index=2)
DRIVER = component(3, game_object_index=2)


def test_rig_states_give_the_anchor_and_the_driver_of_the_camera(tmp_path):
    path = tmp_path / "record.plm"
    write_record(
        path,
        [
            [
                (
                    frame(
                        1,
                        *created(1, None, "XR Origin"),
                        *created(2, None, "Main Camera"),
                        XROriginCreate(component=ORIGIN),
                        XROriginUpdate(
                            component=ORIGIN,
                            enabled=True,
                            camera=CAMERA,
                            camera_floor_offset_object=game_object(2),
                            requested_tracking_origin_mode=RequestedTrackingOriginMode.REQUESTED_TRACKING_ORIGIN_MODE_FLOOR,
                        ),
                        TrackedPoseDriverCreate(component=DRIVER),
                        TrackedPoseDriverUpdate(
                            component=DRIVER,
                            enabled=True,
                            tracking_type=TrackingType.TRACKING_TYPE_ROTATION_AND_POSITION,
                            position_input=InputBindingPaths(
                                paths=["<XRHMD>/centerEyePosition"]
                            ),
                        ),
                    ),
                    1 * S,
                ),
                (
                    frame(
                        2,
                        TrackedPoseDriverUpdate(
                            component=DRIVER, ignore_tracking_state=True
                        ),
                    ),
                    2 * S,
                ),
            ]
        ],
    )
    record = plume.load(path)

    [origin] = record.states("XROrigin").itertuples()
    drivers = record.states("TrackedPoseDriver")

    assert origin.camera == UUID(guid(CAMERA))
    assert origin.requested_tracking_origin_mode == "floor"
    assert drivers.ignore_tracking_state.tolist() == [None, True]
    assert drivers["position_input.paths"].iloc[1] == [
        "<XRHMD>/centerEyePosition"
    ]
