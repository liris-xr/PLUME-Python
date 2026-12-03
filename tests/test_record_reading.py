import re
import struct

import pytest
from delimited_protobuf import write as write_delimited

import plume
from plume.sample.common.marker_pb2 import Marker
from plume.sample.packed_sample_pb2 import PackedSample
from plume.sample.unity.input_action_pb2 import (
    InputAction,
    RawValue,
    RawValueField,
    RawValueLayout,
    ScalarType,
)


def write_record(path, samples):
    """Writes an uncompressed record of (message, timestamp or None)."""
    with open(path, "wb") as file:
        for message, timestamp in samples:
            packed = PackedSample()
            packed.payload.Pack(message)
            if timestamp is not None:
                packed.timestamp = timestamp
            write_delimited(file, packed)


def test_uncompressed_record_reads_its_first_sample(tmp_path):
    path = tmp_path / "record.plm"
    write_record(path, [(Marker(label="first"), 5)])

    reader = plume.load(str(path))
    [marker] = reader.markers().itertuples()

    assert (marker.label, marker.time) == ("first", 5e-9)


def test_a_record_without_metadata_is_named(tmp_path):
    path = tmp_path / "empty.plm"
    path.touch()

    with pytest.raises(ValueError, match=re.escape(str(path))):
        plume.Record(str(path)).metadata


def test_raw_value_without_layout_is_skipped(tmp_path):
    def action(value):
        return InputAction(
            name="Pose",
            raw=RawValue(type="Count", data=struct.pack("<I", value)),
        )

    layout = RawValueLayout(
        type="Count",
        size=4,
        fields=[
            RawValueField(
                name="value",
                offset=0,
                type=ScalarType.SCALAR_TYPE_UINT32,
                count=1,
            )
        ],
    )
    path = tmp_path / "record.plm"
    write_record(path, [(action(1), 1), (layout, None), (action(2), 2)])

    reader = plume.load(str(path))
    with pytest.warns(UserWarning, match="Count"):
        values = list(reader.inputs().value)

    assert values == [None, {"value": 2}]


def test_reads_the_input_actions_of_the_test_record():
    reader = plume.load("tests/data/record.plm")
    assert len(reader.inputs()) == 446
