import hashlib

import numpy as np
import pyxdf
from google.protobuf.timestamp_pb2 import Timestamp

import plume
from plume.sample.common.marker_pb2 import Marker
from plume.sample.lsl.lsl_stream_pb2 import (
    StreamClockOffset,
    StreamOpen,
    StreamSample,
)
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

ECG_XML_HEADER = """<?xml version="1.0"?>
<info>
    <name>ECG</name>
    <type>ECG</type>
    <channel_count>1</channel_count>
    <channel_format>int16</channel_format>
    <nominal_srate>0</nominal_srate>
</info>
"""

S = 1_000_000_000

# Output of the exporter. Read by pyxdf, its export of a real record gives the
# same streams as the previous exporter (a chunk per sample).
EXPECTED_SHA1 = "dc1e820fba3e582257a12a4e26ac4835ac96d49a"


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

    plume.load(record).export_xdf(str(output))

    assert hashlib.sha1(output.read_bytes()).hexdigest() == EXPECTED_SHA1


def test_xdf_export_reads_back_with_pyxdf(tmp_path):
    record = tmp_path / "record.plm"
    # More samples than a chunk holds.
    times_ns = 1_000_000 + 10_000_000 * np.arange(2500, dtype=np.int64)
    samples = []
    for i, time_ns in enumerate(times_ns):
        sample = StreamSample(stream_id="eeg")
        sample.float_values.value.extend([i, -i / 2])
        samples.append((sample, int(time_ns)))
    ecg = StreamSample(stream_id="ecg")
    ecg.int16_values.value.append(-7)
    write_record(
        record,
        [
            [
                (RecordMetadata(name="xdf"), None),
                (frame(1), 0),
                (StreamOpen(stream_id="eeg", xml_header=STREAM_XML_HEADER), 1),
                (StreamOpen(stream_id="ecg", xml_header=ECG_XML_HEADER), 1),
                *samples,
                (ecg, 5_000_000),
                (Marker(label="start"), 3_000_000),
                (Marker(label="end"), 4_000_000),
            ]
        ],
    )
    output = tmp_path / "record.xdf"

    plume.load(record).export_xdf(str(output))
    streams = read_xdf(output, dejitter_timestamps=False)

    eeg = streams["EEG"]
    np.testing.assert_array_equal(eeg["time_stamps"], times_ns / 1e9)
    np.testing.assert_array_equal(
        eeg["time_series"], [[i, -i / 2] for i in range(2500)]
    )
    assert eeg["footer"]["info"]["sample_count"] == ["2500"]
    assert streams["ECG"]["time_series"].tolist() == [[-7]]
    assert streams["ECG"]["time_stamps"].tolist() == [0.005]
    assert streams["Markers"]["time_series"] == [["start"], ["end"]]
    assert streams["Markers"]["time_stamps"].tolist() == [0.003, 0.004]


def test_xdf_export_writes_the_clock_offsets(tmp_path):
    """The LSL timestamps are written in the clock of their stream, with the
    offsets mapping it to the record's, that the recorder applied."""
    record = tmp_path / "record.plm"
    eeg_times_ns = [S - 10_000_000, S, S + 10_000_000]
    ecg_times_ns = [2 * S + k * S for k in range(5)]
    # The ECG clock drifts.
    ecg_offsets = [0.5 + 1e-3 * k for k in range(5)]
    samples = [
        (StreamOpen(stream_id="eeg", xml_header=STREAM_XML_HEADER), 1),
        (StreamOpen(stream_id="ecg", xml_header=ECG_XML_HEADER), 1),
        # Before the first offset of its stream: offset by it.
        (eeg_sample(0), eeg_times_ns[0]),
        (StreamClockOffset(stream_id="eeg", offset=2.0), eeg_times_ns[1]),
        (eeg_sample(1), eeg_times_ns[1]),
        (eeg_sample(2), eeg_times_ns[2]),
    ]
    for time_ns, offset in zip(ecg_times_ns, ecg_offsets):
        ecg = StreamSample(stream_id="ecg")
        ecg.int16_values.value.append(1)
        samples += [
            (StreamClockOffset(stream_id="ecg", offset=offset), time_ns),
            (ecg, time_ns),
        ]
    write_record(
        record, [[(RecordMetadata(name="xdf"), None), (frame(1), 0), *samples]]
    )
    output = tmp_path / "record.xdf"

    plume.load(record).export_xdf(str(output), include_markers=False)
    raw = read_xdf(
        output, synchronize_clocks=False, dejitter_timestamps=False
    )
    synchronized = read_xdf(output, dejitter_timestamps=False)

    eeg_times = np.array(eeg_times_ns) / S
    ecg_times = np.array(ecg_times_ns) / S
    np.testing.assert_allclose(raw["EEG"]["time_stamps"], eeg_times - 2)
    np.testing.assert_allclose(
        raw["ECG"]["time_stamps"], ecg_times - ecg_offsets
    )
    np.testing.assert_allclose(
        raw["ECG"]["clock_times"], raw["ECG"]["time_stamps"]
    )
    assert raw["ECG"]["clock_values"] == ecg_offsets
    np.testing.assert_allclose(
        synchronized["EEG"]["time_stamps"], eeg_times, atol=1e-9
    )
    np.testing.assert_allclose(
        synchronized["ECG"]["time_stamps"], ecg_times, atol=1e-9
    )


def eeg_sample(i):
    sample = StreamSample(stream_id="eeg")
    sample.float_values.value.extend([i, -i])
    return sample


def read_xdf(path, **options):
    """The streams of an XDF file read by pyxdf, by name."""
    streams, _ = pyxdf.load_xdf(str(path), **options)
    return {stream["info"]["name"][0]: stream for stream in streams}
