"""Writing of XDF files (https://github.com/sccn/xdf/wiki/Specifications)."""

from __future__ import annotations

import datetime
import struct
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from enum import Enum
from typing import Any

import numpy as np

CHANNEL_FORMATS = {
    "double64": np.float64,
    "float32": np.float32,
    "string": str,
    "int32": np.int32,
    "int16": np.int16,
    "int8": np.int8,
    "int64": np.int64,
}

# The samples of a stream are written by chunks of this many samples.
SAMPLES_PER_CHUNK = 1000


# The stream of the markers of a record.
MARKERS_STREAM_XML_HEADER = """<?xml version="1.0"?>
<info>
    <source_id>plume_xdf_exporter</source_id>
    <name>Markers</name>
    <type>Markers</type>
    <channel_count>1</channel_count>
    <channel_format>string</channel_format>
    <nominal_srate>0.0</nominal_srate>
</info>
"""


class ChunkTag(Enum):
    FILE_HEADER = 1
    STREAM_HEADER = 2
    SAMPLES = 3
    CLOCK_OFFSET = 4
    BOUNDARY = 5
    STREAM_FOOTER = 6


@dataclass
class _Stream:
    channel_format: str
    first_timestamp_s: float | None = None
    last_timestamp_s: float | None = None
    sample_count: int = 0
    # Not written yet: the samples of the next chunk.
    timestamps_s: list[float] = field(default_factory=list)
    samples: list[Any] = field(default_factory=list)


class XDFWriter:
    """Writes streams of timestamped samples to an XDF file."""

    def __init__(self, filepath: str, start_time: datetime.datetime):
        self._output = open(filepath, "wb")
        self._streams: dict[int, _Stream] = {}
        self._output.write(b"XDF:")
        self._write_chunk(
            ChunkTag.FILE_HEADER,
            _xml("info", version="1.0", datetime=_format_time(start_time)),
        )

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

    def close(self):
        for stream_id in self._streams:
            self._write_samples(stream_id)
        for stream_id, stream in self._streams.items():
            self._write_chunk(
                ChunkTag.STREAM_FOOTER,
                _xml(
                    "info",
                    first_timestamp=_format_timestamp(
                        stream.first_timestamp_s
                    ),
                    last_timestamp=_format_timestamp(stream.last_timestamp_s),
                    sample_count=str(stream.sample_count),
                ),
                stream_id,
            )
        self._output.close()

    def create_stream(self, xml_header: str) -> int:
        """Writes the header of a new stream.

        Args:
            xml_header: The LSL info of the stream.

        Returns:
            The id of the stream, from 1.

        Raises:
            ValueError: If the header has no supported channel format.
        """
        channel_format = ET.fromstring(xml_header).findtext("channel_format")
        if channel_format not in CHANNEL_FORMATS:
            raise ValueError(f"Unsupported channel format {channel_format}.")

        stream_id = len(self._streams) + 1
        self._streams[stream_id] = _Stream(channel_format)
        self._write_chunk(
            ChunkTag.STREAM_HEADER, xml_header.encode("utf-8"), stream_id
        )
        return stream_id

    def write_stream_sample(
        self, stream_id: int, sample: Any, timestamp_s: float
    ):
        """Writes a sample: a value, or a list of a value per channel."""
        stream = self._streams[stream_id]
        stream.timestamps_s.append(timestamp_s)
        stream.samples.append(sample)
        if len(stream.samples) == SAMPLES_PER_CHUNK:
            self._write_samples(stream_id)

        if stream.sample_count == 0:
            stream.first_timestamp_s = stream.last_timestamp_s = timestamp_s
        stream.first_timestamp_s = min(stream.first_timestamp_s, timestamp_s)
        stream.last_timestamp_s = max(stream.last_timestamp_s, timestamp_s)
        stream.sample_count += 1

    def write_clock_offset(
        self, stream_id: int, collection_time_s: float, offset_s: float
    ):
        """Writes the offset to add to the timestamps of a stream to map them
        to the clock of the file, measured at a time of the stream's clock."""
        self._write_chunk(
            ChunkTag.CLOCK_OFFSET,
            struct.pack("<dd", collection_time_s, offset_s),
            stream_id,
        )

    def _write_samples(self, stream_id: int):
        """Writes the samples not written yet of a stream, as one chunk."""
        stream = self._streams[stream_id]
        timestamps_s, samples = stream.timestamps_s, stream.samples
        if not samples:
            return
        dtype = CHANNEL_FORMATS[stream.channel_format]
        content = [_fixed_length_integer(len(samples))]
        if dtype is str:
            for timestamp_s, sample in zip(timestamps_s, samples):
                content.append(b"\x08" + struct.pack("<d", timestamp_s))
                for value in np.atleast_1d(np.array(sample, dtype=str)):
                    encoded = value.encode("utf-8")
                    size = _variable_length_integer(len(encoded))
                    content += [size, encoded]
        else:
            values = np.array(samples, dtype=dtype).reshape(len(samples), -1)
            value_type = values.dtype.newbyteorder("<")
            # Each sample is the size of its timestamp in bytes, its
            # timestamp, then its values.
            rows = np.empty(
                len(samples),
                dtype=[
                    ("timestamp_size", "u1"),
                    ("timestamp", "<f8"),
                    ("values", value_type, values.shape[1:]),
                ],
            )
            rows["timestamp_size"] = 8
            rows["timestamp"] = timestamps_s
            rows["values"] = values
            content.append(rows.tobytes())
        self._write_chunk(ChunkTag.SAMPLES, b"".join(content), stream_id)
        timestamps_s.clear()
        samples.clear()

    def _write_chunk(
        self, tag: ChunkTag, content: bytes, stream_id: int | None = None
    ):
        header = struct.pack("<H", tag.value)
        if stream_id is not None:
            header += struct.pack("<I", stream_id)
        length = len(header) + len(content)
        self._output.write(_variable_length_integer(length) + header + content)


def _variable_length_integer(value: int) -> bytes:
    if value <= 127:
        return b"\x01" + struct.pack("<B", value)
    if value <= 0xFFFFFFFF:
        return b"\x04" + struct.pack("<I", value)
    return b"\x08" + struct.pack("<Q", value)


def _fixed_length_integer(value: int) -> bytes:
    return b"\x04" + struct.pack("<I", value)


def _xml(tag: str, **children: str) -> bytes:
    element = ET.Element(tag)
    for child_tag, text in children.items():
        ET.SubElement(element, child_tag).text = text
    return ET.tostring(element, xml_declaration=True, encoding="utf-8")


def _format_time(time: datetime.datetime) -> str:
    """Formats the time as ISO 8601 in UTC, e.g. 2024-01-31T12:00:00+00:00."""
    text = time.astimezone(datetime.timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%S%z"
    )
    return f"{text[:-2]}:{text[-2:]}"


def _format_timestamp(timestamp_s: float | None) -> str:
    return str(np.float64(np.nan if timestamp_s is None else timestamp_s))
