"""Decoding of the LabStreamingLayer samples of a record."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from typing import Dict, Iterator
from uuid import UUID
from warnings import warn

from plume.decoder.sample_stream_reader import SampleStreamReader
from plume.proxy.lsl.stream import (
    LslStreamInfo,
    LslStreamSample,
    StreamChannelFormat,
)
from plume.sample.lsl.lsl_stream_pb2 import StreamOpen, StreamSample


def read_lsl_samples(reader: SampleStreamReader) -> Iterator[LslStreamSample]:
    """Reads the LSL samples, in record order: ordered per stream, not across
    streams."""
    streams: Dict[str, LslStreamInfo] = {}
    for time_ns, sample in reader.samples(StreamOpen, StreamSample):
        if isinstance(sample, StreamOpen):
            streams.setdefault(
                sample.stream_id, _decode_stream_info(sample.xml_header)
            )
            continue

        stream_info = streams.get(sample.stream_id)
        # Without its stream's info (e.g. a truncated record), a sample cannot
        # be interpreted.
        if stream_info is None:
            warn(f"No info for stream {sample.stream_id}: sample skipped.")
            continue

        values_field = sample.WhichOneof("values")
        if values_field is not None:
            yield LslStreamSample(
                stream_id=sample.stream_id,
                stream_info=stream_info,
                time_ns=time_ns,
                values=getattr(sample, values_field).value,
            )


def _decode_stream_info(xml_header: str) -> LslStreamInfo:
    text = ET.fromstring(xml_header).findtext

    def parsed(tag, parse):
        value = text(tag)
        return parse(value) if value else None

    return LslStreamInfo(
        name=text("name"),
        type=text("type"),
        channel_count=parsed("channel_count", int),
        nominal_sample_rate=parsed("nominal_srate", float),
        channel_format=parsed("channel_format", StreamChannelFormat),
        source_id=text("source_id"),
        created_at=parsed("created_at", float),
        uid=parsed("uid", UUID),
        version=text("version"),
        hostname=text("hostname"),
        v4address=text("v4address"),
        v4data_port=text("v4data_port"),
        v4service_port=text("v4service_port"),
        v6address=text("v6address"),
        v6data_port=text("v6data_port"),
        v6service_port=text("v6service_port"),
        desc=text("desc"),
        raw_xml_header=xml_header,
    )
