"""Decoding of the LabStreamingLayer samples of a record."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from collections.abc import Iterator
from typing import Any
from warnings import warn

from plume.decoder.sample_stream_reader import SampleStreamReader
from plume.sample.lsl.lsl_stream_pb2 import StreamOpen, StreamSample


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


def stream_info(xml_header: str) -> dict[str, Any]:
    """Returns the info of a stream from its LSL XML header: name, type,
    channel_count, nominal_srate, channel_format, source_id..."""
    info = {child.tag: child.text for child in ET.fromstring(xml_header)}
    for tag, parse in (("channel_count", int), ("nominal_srate", float)):
        if info.get(tag):
            info[tag] = parse(info[tag])
    return info
