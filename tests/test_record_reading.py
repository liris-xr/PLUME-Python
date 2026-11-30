import struct

import pytest
from delimited_protobuf import write as write_delimited

from plume.decoder.input_action_decoder import InputActionDecoder
from plume.decoder.sample_stream_reader import SampleStreamReader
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

    with SampleStreamReader.open(str(path)) as reader:
        marker, timestamp = reader.parse_next(Marker)

    assert (marker.label, timestamp) == ("first", 5)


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

    decoder = InputActionDecoder(str(path))
    try:
        with pytest.warns(UserWarning, match="Count"):
            values = [input_action.value for input_action in decoder]
    finally:
        decoder.close()

    assert values == [None, {"value": 2}]
