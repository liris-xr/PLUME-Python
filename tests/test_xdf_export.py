import hashlib

from google.protobuf.timestamp_pb2 import Timestamp

from plume.export.xdf_exporter import export_xdf_from_record
from plume.sample.common.marker_pb2 import Marker
from plume.sample.lsl.lsl_stream_pb2 import StreamOpen, StreamSample
from plume.sample.record_pb2 import RecordMetadata
from records import frame, write_record

STREAM_XML_HEADER = """<?xml version="1.0"?>
<info>
    <name>EEG</name>
    <type>EEG</type>
    <channel_count>2</channel_count>
    <channel_format>float32</channel_format>
    <nominal_srate>100</nominal_srate>
</info>
"""

# Output of the exporter checked against the XDF of a real record.
EXPECTED_SHA1 = "a35bac75e1fe2e4bd1f60969f96bf423bb5be496"


def test_xdf_export_gives_the_same_file(tmp_path):
    record = tmp_path / "record.plm"
    sample = StreamSample(stream_id="eeg")
    sample.float_values.value.extend([1.5, -2.0])
    write_record(
        record,
        [
            [
                (
                    RecordMetadata(
                        name="xdf", start_time=Timestamp(seconds=1_700_000_000)
                    ),
                    None,
                ),
                (frame(1), 0),
                (StreamOpen(stream_id="eeg", xml_header=STREAM_XML_HEADER), 1),
                (sample, 2_000_000),
                (Marker(label="start"), 3_000_000),
            ]
        ],
    )
    output = tmp_path / "record.xdf"

    export_xdf_from_record(str(record), str(output))

    assert hashlib.sha1(output.read_bytes()).hexdigest() == EXPECTED_SHA1
