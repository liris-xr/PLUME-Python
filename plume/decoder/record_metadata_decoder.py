from plume.proxy.record_metadata import RecordMetadata, RecorderVersion

from plume.decoder.sample_stream_reader import SampleStreamReader
from plume.sample.record_pb2 import RecordMetadata as RecordMetadataSample
from plume.sample.record_pb2 import Keyframe, RecordMetrics

import datetime
from typing import Optional, Sequence
from warnings import warn

from delimited_protobuf import read as _read_delimited
from google.protobuf.message import DecodeError


def decode_record_metadata(filepath: str) -> RecordMetadata:
    with open(filepath, "rb") as f:
        with SampleStreamReader(f) as reader:
            metadata_sample, _ = reader.parse_next(RecordMetadataSample)

            if metadata_sample is None:
                raise ValueError("Record metadata not found")

            return RecordMetadata(
                recorder_version=RecorderVersion(
                    name=metadata_sample.recorder_version.name,
                    major=metadata_sample.recorder_version.major,
                    minor=metadata_sample.recorder_version.minor,
                    patch=metadata_sample.recorder_version.patch,
                ),
                start_time=metadata_sample.start_time.ToDatetime(
                    tzinfo=datetime.timezone.utc
                ),
                name=metadata_sample.name,
                extra_metadata=metadata_sample.extra_metadata,
            )


def decode_record_metrics(filepath: str) -> RecordMetrics:
    """Reads the metrics of the record from its .meta file.

    Raises:
        FileNotFoundError: If the record has no .meta file.
        DecodeError: If the .meta file is truncated or corrupt.
    """
    with open(filepath + ".meta", "rb") as f:
        _read_delimited(f, RecordMetadataSample)
        return _read_delimited(f, RecordMetrics)


def last_keyframe(
    keyframes: Sequence[Keyframe],
    time_ns: Optional[int] = None,
    frame_number: Optional[int] = None,
) -> Optional[Keyframe]:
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


def find_keyframe_offset(filepath: str, time_ns: int) -> int:
    """Returns the offset in the record file of the last keyframe before the
    time, from which the record can be decoded, or 0 if there is none."""
    # The .meta is rewritten in place while recording: a crash can leave it
    # partly written.
    try:
        keyframes = decode_record_metrics(filepath).keyframes
    except (OSError, DecodeError) as e:
        warn(
            f"Unreadable .meta file for {filepath} ({e}): decoding from "
            "the start."
        )
        return 0

    keyframe = last_keyframe(keyframes, time_ns)
    return 0 if keyframe is None else keyframe.offset
