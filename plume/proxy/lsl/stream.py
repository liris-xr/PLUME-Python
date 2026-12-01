from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional, Union
from uuid import UUID


class StreamChannelFormat(Enum):
    """The format of the channels of a stream, as named in its LSL info."""

    UNDEFINED = "undefined"
    DOUBLE64 = "double64"
    FLOAT32 = "float32"
    INT8 = "int8"
    INT16 = "int16"
    INT32 = "int32"
    INT64 = "int64"
    STRING = "string"

    @classmethod
    def _missing_(cls, value):
        return cls.UNDEFINED


@dataclass(frozen=True)
class LslStreamInfo:
    """The info of a stream, from its XML header. Missing fields are None."""

    name: Optional[str]
    type: Optional[str]
    channel_count: Optional[int]
    nominal_sample_rate: Optional[float]
    channel_format: Optional[StreamChannelFormat]
    source_id: Optional[str]
    created_at: Optional[float]
    uid: Optional[UUID]
    version: Optional[str]
    hostname: Optional[str]
    v4address: Optional[str]
    v4data_port: Optional[str]
    v4service_port: Optional[str]
    v6address: Optional[str]
    v6data_port: Optional[str]
    v6service_port: Optional[str]
    desc: Optional[str]
    raw_xml_header: str = field(repr=False)


@dataclass(frozen=True)
class LslStreamSample:
    # Identifies the stream in the record: two streams can share their info.
    stream_id: str
    stream_info: LslStreamInfo = field(repr=False)
    time_ns: int
    values: List[Union[float, int, str]]

    @property
    def time_s(self) -> float:
        return self.time_ns / 1e9
