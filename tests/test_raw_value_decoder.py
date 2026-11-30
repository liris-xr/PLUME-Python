import enum
import struct

import numpy as np
import pytest

from plume.decoder.raw_value_decoder import RawValueDecoder
from plume.sample.unity.input_action_pb2 import (
    EnumDescription,
    EnumMember,
    RawValueField,
    RawValueLayout,
    ScalarType,
)

# As the recorder measures UnityEngine.InputSystem.XR.PoseState, trimmed.
POSE_LAYOUT = RawValueLayout(
    type="UnityEngine.InputSystem.XR.PoseState",
    size=20,
    fields=[
        RawValueField(
            name="isTracked",
            offset=0,
            type=ScalarType.SCALAR_TYPE_BOOL,
            count=1,
        ),
        RawValueField(
            name="trackingState",
            offset=4,
            type=ScalarType.SCALAR_TYPE_UINT32,
            count=1,
            enumeration=EnumDescription(
                flags=True,
                members=[
                    EnumMember(name="None", value=0),
                    EnumMember(name="Position", value=1),
                    EnumMember(name="Rotation", value=2),
                ],
            ),
        ),
        RawValueField(
            name="position.x",
            offset=8,
            type=ScalarType.SCALAR_TYPE_FLOAT32,
            count=1,
        ),
        RawValueField(
            name="position.y",
            offset=12,
            type=ScalarType.SCALAR_TYPE_FLOAT32,
            count=1,
        ),
        RawValueField(
            name="position.z",
            offset=16,
            type=ScalarType.SCALAR_TYPE_FLOAT32,
            count=1,
        ),
    ],
)


def test_decode_names_fields_and_enum_flags():
    data = struct.pack("<?3xI3f", True, 3, 1.5, 2.0, -0.25)

    pose = RawValueDecoder(POSE_LAYOUT).decode(data)

    assert pose["isTracked"] is True
    tracking_state = pose["trackingState"]
    flags = type(tracking_state)
    assert isinstance(tracking_state, enum.IntFlag)
    assert tracking_state == flags["Position"] | flags["Rotation"]
    assert (pose["position.x"], pose["position.y"], pose["position.z"]) == (
        1.5,
        2.0,
        -0.25,
    )


def test_decode_fixed_buffer_as_array():
    layout = RawValueLayout(
        type="Keys",
        size=4,
        fields=[
            RawValueField(
                name="keys",
                offset=0,
                type=ScalarType.SCALAR_TYPE_UINT8,
                count=4,
            )
        ],
    )

    keys = RawValueDecoder(layout).decode(bytes([1, 2, 3, 4]))["keys"]

    np.testing.assert_array_equal(keys, [1, 2, 3, 4])


def test_decode_unsigned_enum_member_recorded_as_negative():
    layout = RawValueLayout(
        type="Mask",
        size=8,
        fields=[
            RawValueField(
                name="value",
                offset=0,
                type=ScalarType.SCALAR_TYPE_UINT64,
                count=1,
                enumeration=EnumDescription(
                    members=[EnumMember(name="All", value=-1)]
                ),
            )
        ],
    )

    value = RawValueDecoder(layout).decode(bytes([255] * 8))["value"]

    assert value.name == "All"


def test_decode_rejects_wrong_size():
    with pytest.raises(ValueError):
        RawValueDecoder(POSE_LAYOUT).decode(bytes(19))
