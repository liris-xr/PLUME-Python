"""PLUME records, the entry point of PLUME-Python."""

from __future__ import annotations

import fnmatch
import math
import os
from functools import cached_property
from typing import Iterator, Optional, Tuple, Type, Union
from uuid import UUID
from warnings import warn

import pandas as pd
from google.protobuf.message import DecodeError, Message

from plume.decoder.frame.frame_decoder import FrameDecoder
from plume.decoder.input_action_decoder import read_input_actions
from plume.decoder.lsl_stream_decoder import read_lsl_samples, stream_info
from plume.decoder.record_metadata_decoder import (
    decode_record_metadata,
    decode_record_metrics,
    last_keyframe,
)
from plume.decoder.sample_stream_reader import SampleStreamReader
from plume.decoder.values import enum_name
from plume.export.xdf_writer import MARKERS_STREAM_XML_HEADER, XDFWriter
from plume.proxy.record_metadata import RecordMetadata
from plume.proxy.unity.frame import Frame
from plume.sample.common.marker_pb2 import Marker
from plume.sample.lsl.lsl_stream_pb2 import StreamOpen
from plume.sample.record_pb2 import Keyframe, RecordMetrics
from plume.sample.unity.xritk.xritk_interaction_pb2 import (
    XRITKInteraction,
    XRITKInteractionType,
)

# A time in seconds since the start of the record, or a marker label.
Time = Union[float, str]

NS_PER_S = 1_000_000_000


def load(path: Union[str, os.PathLike]) -> Record:
    """Opens a PLUME record. Its data is read from the file when requested."""
    return Record(os.fspath(path))


class Record:
    """A PLUME record.

    Times are in seconds since the start of the record. Wherever a time is
    expected, the label of a marker can be given for the time of its first
    occurrence.

    Each method reads what it needs from the file when it is called: keep the
    results that you use several times.
    """

    def __init__(self, path: str, start: float = 0.0, end: float = math.inf):
        self.path = path
        self._start = start
        self._end = end

    def __repr__(self) -> str:
        return f"Record({self.path!r}, start={self._start}, end={self._end})"

    @cached_property
    def metadata(self) -> RecordMetadata:
        return decode_record_metadata(self.path)

    @cached_property
    def duration(self) -> float:
        """The duration of the record, or of its time window, in seconds."""
        if self._metrics is not None and self._metrics.duration:
            last_ns = self._metrics.duration
        else:
            with self._open() as reader:
                times = (t for t, _ in reader.samples() if t is not None)
                last_ns = max(times, default=0)
        return min(self._end, last_ns / NS_PER_S) - self._start

    def between(
        self, start: Optional[Time] = None, end: Optional[Time] = None
    ) -> Record:
        """The part of the record between two times, both included: a record
        whose methods only give the data of that time window."""
        return Record(
            self.path,
            self._start
            if start is None
            else max(self._start, self._time(start)),
            self._end if end is None else min(self._end, self._time(end)),
        )

    def at(
        self, time: Optional[Time] = None, *, frame: Optional[int] = None
    ) -> Frame:
        """The state of the scenes after the last frame at or before a time,
        or a frame number.

        The state is decoded from the last keyframe before the target, a few
        seconds of frames at most.

        Raises:
            ValueError: If not exactly one of time and frame is given, or if
                there is no frame at or before the target.
        """
        if (time is None) == (frame is None):
            raise ValueError("Expected either a time or a frame number.")

        time_ns = None if time is None else _to_ns(self._time(time))
        with self._open(self._last_keyframe(time_ns, frame)) as reader:
            state = FrameDecoder(reader).decode_until(time_ns, frame)
        if state is None:
            target = time if frame is None else f"frame {frame}"
            raise ValueError(f"No frame at or before {target}.")
        return state

    def frames(
        self, start: Optional[Time] = None, end: Optional[Time] = None
    ) -> Iterator[Frame]:
        """The state of the scenes after each frame between two times.

        A single frame object is updated at each step: use at() to keep the
        state at a time.
        """
        start_ns = _to_ns(max(self._start, self._time(start or 0.0)))
        end_s = self._end if end is None else min(self._end, self._time(end))
        keyframe = self._last_keyframe(start_ns) if start_ns > 0 else None
        with self._open(keyframe) as reader:
            frames = FrameDecoder(reader)
            if start_ns > 0:
                frames.decode_until(time_ns=start_ns - 1)
            for frame in frames:
                if frame.time_s > end_s:
                    return
                yield frame

    def markers(self) -> pd.DataFrame:
        """The markers: columns time and label."""
        rows = [
            {"time": time_ns / NS_PER_S, "label": marker.label}
            for time_ns, marker in self._read(Marker)
        ]
        return pd.DataFrame(rows, columns=["time", "label"])

    def inputs(self, action: Optional[str] = None) -> pd.DataFrame:
        """The input actions, all or those whose name matches a glob pattern.

        Columns: time, action ("Map/Action"), type (value, button,
        passthrough), phase (started, performed, canceled), value, press_point
        (for buttons) and binding_paths. A raw value (e.g. an XR pose) is a
        dict of its fields.
        """
        with self._open() as reader:
            rows = [
                {"time": row.pop("time_ns") / NS_PER_S, **row}
                for row in read_input_actions(reader)
                if self._contains(row["time_ns"])
                and (action is None or fnmatch.fnmatch(row["action"], action))
            ]
        columns = ["time", "action", "type", "phase", "value", "press_point"]
        return pd.DataFrame(rows, columns=[*columns, "binding_paths"])

    def interactions(self) -> pd.DataFrame:
        """The XR Interaction Toolkit interactions: columns time, type (e.g.
        select_enter), interactor and interactable (component guids)."""
        rows = [
            {
                "time": time_ns / NS_PER_S,
                "type": enum_name(XRITKInteractionType.DESCRIPTOR, data.type),
                "interactor": UUID(data.interactor.guid),
                "interactable": UUID(data.interactable.guid),
            }
            for time_ns, data in self._read(XRITKInteraction)
        ]
        columns = ["time", "type", "interactor", "interactable"]
        return pd.DataFrame(rows, columns=columns)

    def streams(self) -> pd.DataFrame:
        """The LSL streams: one row per stream, with its stream_id and the
        info of its XML header (name, type, channel_count, nominal_srate,
        channel_format...)."""
        with self._open() as reader:
            rows = [
                {
                    "stream_id": sample.stream_id,
                    **stream_info(sample.xml_header),
                }
                for _, sample in reader.samples(StreamOpen)
            ]
        return pd.DataFrame(rows)

    def signal(self, stream: str) -> pd.DataFrame:
        """The samples of an LSL stream, given by its name or id: one column
        per channel, indexed by time.

        Raises:
            LookupError: If no stream or several streams have this name.
        """
        streams = self.streams()
        names = streams.get("name", pd.Series(dtype=object))
        matches = streams[(streams.stream_id == stream) | (names == stream)]
        if len(matches) != 1:
            raise LookupError(
                f"{len(matches)} streams named {stream!r}, among "
                f"{sorted(names.dropna())}."
            )

        stream_id = matches.stream_id.iloc[0]
        times, values = [], []
        with self._open() as reader:
            for time_ns, sample_stream, _, sample in read_lsl_samples(reader):
                if sample_stream == stream_id and self._contains(time_ns):
                    times.append(time_ns / NS_PER_S)
                    values.append(sample)
        return pd.DataFrame(values, index=pd.Index(times, name="time"))

    def samples(
        self, *message_types: Type[Message]
    ) -> Iterator[Tuple[Optional[float], Message]]:
        """The recorded samples of the given types (all if none), as raw
        protobuf messages with their time, None for timeless samples.

        Timeless samples are repeated at the start of each record segment,
        and read once. A sample of an unknown type is read as a
        google.protobuf.Any.
        """
        with self._open() as reader:
            for time_ns, sample in reader.samples(*message_types):
                if time_ns is None:
                    yield None, sample
                elif self._contains(time_ns):
                    yield time_ns / NS_PER_S, sample

    def export_xdf(self, path: str, include_markers: bool = True):
        """Writes the LSL streams, and the markers as a stream, to an XDF
        file."""
        with XDFWriter(path, self.metadata.start_time) as writer:
            if include_markers:
                markers = writer.create_stream(MARKERS_STREAM_XML_HEADER)
                for time, label in self.markers().itertuples(index=False):
                    writer.write_stream_sample(markers, label, time)

            xdf_streams = {}
            with self._open() as reader:
                for time_ns, stream, header, values in read_lsl_samples(
                    reader
                ):
                    if not self._contains(time_ns):
                        continue
                    if stream not in xdf_streams:
                        xdf_streams[stream] = writer.create_stream(header)
                    writer.write_stream_sample(
                        xdf_streams[stream], values, time_ns / NS_PER_S
                    )

    @cached_property
    def _metrics(self) -> Optional[RecordMetrics]:
        try:
            return decode_record_metrics(self.path)
        except (OSError, DecodeError) as e:
            # The .meta is rewritten in place while recording: a crash can
            # leave it partly written.
            warn(
                f"Unreadable .meta file for {self.path} ({e}): seeking "
                "decodes from the start."
            )
            return None

    @cached_property
    def _marker_times(self) -> dict:
        times = {}
        with self._open() as reader:
            for time_ns, marker in reader.samples(Marker):
                times.setdefault(marker.label, time_ns / NS_PER_S)
        return times

    def _time(self, time: Time) -> float:
        """Returns a time in seconds, given as such or by a marker label."""
        if not isinstance(time, str):
            return float(time)
        if time not in self._marker_times:
            raise ValueError(
                f"No marker {time!r}, among {sorted(self._marker_times)}."
            )
        return self._marker_times[time]

    def _contains(self, time_ns: int) -> bool:
        return self._start <= time_ns / NS_PER_S <= self._end

    def _read(
        self, *message_types: Type[Message]
    ) -> Iterator[Tuple[int, Message]]:
        """The samples of the given types, also inside the frames, in the
        time window."""
        with self._open() as reader:
            for time_ns, item in reader.items(*message_types):
                if time_ns is not None and self._contains(time_ns):
                    yield time_ns, item

    def _last_keyframe(
        self, time_ns: Optional[int] = None, frame: Optional[int] = None
    ) -> Optional[Keyframe]:
        keyframes = self._metrics.keyframes if self._metrics else []
        return last_keyframe(keyframes, time_ns, frame)

    def _open(self, keyframe: Optional[Keyframe] = None) -> SampleStreamReader:
        offset = 0 if keyframe is None else keyframe.offset
        return SampleStreamReader.open(self.path, offset)


def _to_ns(time_s: float) -> int:
    return round(time_s * NS_PER_S)
