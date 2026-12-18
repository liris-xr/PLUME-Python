"""Decoding of the metadata, metrics and keyframes of a record."""

from __future__ import annotations

import datetime
from collections.abc import Sequence

from delimited_protobuf import read as read_delimited

from plume.decoder.sample_stream_reader import SampleStreamReader
from plume.proxy.record_metadata import RecorderVersion, RecordMetadata
from plume.sample.record_pb2 import Keyframe, RecordMetrics
from plume.sample.record_pb2 import RecordMetadata as RecordMetadataSample


def decode_record_metadata(filepath: str) -> RecordMetadata:
    """Reads the metadata of a record, its first sample.

    Raises:
        ValueError: If the record has no metadata.
    """
    with SampleStreamReader.open(filepath) as reader:
        _, sample = next(reader.samples(RecordMetadataSample), (None, None))

    if sample is None:
        raise ValueError(
            f"No record metadata in {filepath}: is it a non-empty PLUME "
            "record (.plm)?"
        )

    version = sample.recorder_version
    # In the time zone of the recording computer, when recorded.
    time_zone = datetime.timezone.utc
    if sample.HasField("utc_offset"):
        time_zone = datetime.timezone(
            datetime.timedelta(minutes=sample.utc_offset)
        )
    return RecordMetadata(
        recorder_version=RecorderVersion(
            version.name, version.major, version.minor, version.patch
        ),
        start_time=sample.start_time.ToDatetime(tzinfo=time_zone),
        name=sample.name,
        extra_metadata=sample.extra_metadata,
    )


def decode_record_metrics(filepath: str) -> RecordMetrics:
    """Reads the metrics of a record from its .meta file.

    Raises:
        FileNotFoundError: If the record has no .meta file.
        DecodeError: If the .meta file is truncated or corrupt.
    """
    with open(filepath + ".meta", "rb") as f:
        read_delimited(f, RecordMetadataSample)
        return read_delimited(f, RecordMetrics)


def last_keyframe(
    keyframes: Sequence[Keyframe],
    time_ns: int | None = None,
    frame_number: int | None = None,
) -> Keyframe | None:
    """Returns the last keyframe at or before the time or the frame number,
    or None if there is none."""
    return max(
        (
            k
            for k in keyframes
            if (time_ns is None or k.timestamp <= time_ns)
            and (frame_number is None or k.frame_number <= frame_number)
        ),
        key=lambda k: k.offset,
        default=None,
    )
