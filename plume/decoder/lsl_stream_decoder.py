"""Decoding of the LabStreamingLayer samples of a record."""

from __future__ import annotations

import bisect
import xml.etree.ElementTree as ET
from collections.abc import Iterable, Iterator, Sequence
from typing import Any
from warnings import warn

from plume.decoder.sample_stream_reader import SampleStreamReader
from plume.sample.lsl.lsl_stream_pb2 import (
    StreamClockOffset,
    StreamOpen,
    StreamSample,
)


def read_lsl_samples(
    reader: SampleStreamReader,
) -> Iterator[tuple[int, str, str, list[Any]]]:
    """Reads the LSL samples, as (time in ns, stream id, XML header of the
    stream, values), in record order: ordered per stream, not across
    streams."""
    headers: dict[str, str] = {}
    for time_ns, sample in reader.samples(StreamOpen, StreamSample):
        if isinstance(sample, StreamOpen):
            headers.setdefault(sample.stream_id, sample.xml_header)
            continue

        header = headers.get(sample.stream_id)
        # Without its stream's info (e.g. a truncated record), a sample cannot
        # be interpreted.
        if header is None:
            warn(f"No info for stream {sample.stream_id}: sample skipped.")
            continue

        values_field = sample.WhichOneof("values")
        if values_field is not None:
            values = list(getattr(sample, values_field).value)
            yield time_ns, sample.stream_id, header, values


def clock_offsets(
    samples: Iterable[tuple[int, StreamClockOffset]],
) -> dict[str, list[tuple[int, float]]]:
    """Returns the clock offsets of the LSL streams, by stream id: (time in
    ns from which it applies, offset in seconds that the recorder added to
    the LSL timestamps of the stream), in time order.

    Args:
        samples: The clock offset samples, with their time in ns.
    """
    offsets: dict[str, list[tuple[int, float]]] = {}
    for time_ns, sample in samples:
        offsets.setdefault(sample.stream_id, []).append(
            (time_ns, sample.offset)
        )
    return {
        stream_id: sorted(stream_offsets, key=lambda o: o[0])
        for stream_id, stream_offsets in offsets.items()
    }


def offset_at(offsets: Sequence[tuple[int, float]], time_ns: int) -> float:
    """Returns the clock offset applied to a sample of a stream: its last
    offset at or before the time of the sample, else its first offset.

    Args:
        offsets: The (time in ns, offset in seconds) of the stream, in time
            order.
        time_ns: The time of the sample.
    """
    index = bisect.bisect_right(offsets, time_ns, key=lambda o: o[0])
    return offsets[max(index - 1, 0)][1]


def stream_info(xml_header: str) -> dict[str, Any]:
    """Returns the info of a stream from its LSL XML header: name, type,
    channel_count, nominal_srate, channel_format, source_id..."""
    info = {child.tag: child.text for child in ET.fromstring(xml_header)}
    for tag, parse in (("channel_count", int), ("nominal_srate", float)):
        if info.get(tag):
            info[tag] = parse(info[tag])
    return info
