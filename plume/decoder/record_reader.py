"""Reading of PLUME record files."""

from __future__ import annotations

from copy import deepcopy
from functools import cached_property
from typing import Callable, Iterator, List, Optional, Tuple, Type, TypeVar
from warnings import warn

from google.protobuf.message import DecodeError, Message

from plume.decoder.frame.frame_decoder import FrameDecoder
from plume.decoder.input_action_decoder import read_input_actions
from plume.decoder.lsl_stream_decoder import read_lsl_samples
from plume.decoder.record_metadata_decoder import (
    decode_record_metadata,
    decode_record_metrics,
    last_keyframe,
)
from plume.decoder.sample_stream_reader import SampleStreamReader
from plume.decoder.transform_tracks import (
    TransformTracks,
    read_transform_tracks,
)
from plume.proxy.common.marker import Marker
from plume.proxy.lsl.stream import LslStreamSample
from plume.proxy.record_metadata import RecordMetadata
from plume.proxy.unity.frame import Frame
from plume.proxy.unity.input_action import InputAction
from plume.sample.common.marker_pb2 import Marker as MarkerSample
from plume.sample.record_pb2 import Keyframe, RecordMetrics

T = TypeVar("T")


class RecordReader:
    """Reads a PLUME record file.

    Each iterator reads the file as it goes, and several can be used at once.
    Closing the reader closes them.
    """

    def __init__(self, filepath: str):
        self.filepath = filepath
        self._readers: List[SampleStreamReader] = []
        self._cursor: Optional[FrameDecoder] = None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

    def close(self):
        for reader in list(self._readers):
            self._close(reader)

    @cached_property
    def metadata(self) -> RecordMetadata:
        return decode_record_metadata(self.filepath)

    @cached_property
    def metrics(self) -> Optional[RecordMetrics]:
        """The duration and keyframes of the record, from its .meta file, or
        None if it is missing or unreadable."""
        try:
            return decode_record_metrics(self.filepath)
        except (OSError, DecodeError) as e:
            # The .meta is rewritten in place while recording: a crash can
            # leave it partly written.
            warn(
                f"Unreadable .meta file for {self.filepath} ({e}): seeking "
                "decodes from the start."
            )
            return None

    def samples(
        self, *message_types: Type[Message]
    ) -> Iterator[Tuple[Optional[int], Message]]:
        """The samples of the record, as (time in ns, message).

        Timeless samples have no time, and are read once. A sample of an
        unknown type is read as a google.protobuf.Any.

        Args:
            message_types: The types of the samples to read, all if none.
        """
        return self._read(lambda reader: reader.samples(*message_types))

    @property
    def frames(self) -> Iterator[Frame]:
        """The state of the scenes after each frame, in a single frame object
        updated at each step."""
        return self.frames_from()

    def frames_from(
        self, start_ns: Optional[int] = None, copy: bool = False
    ) -> Iterator[Frame]:
        """The frames from the given time, decoded from the last keyframe
        before it.

        Args:
            start_ns: Time of the first frame, None for the first frame.
            copy: Whether each frame is a copy, to keep it after the next one.
        """

        def read_frames(reader):
            frames = FrameDecoder(reader)
            if start_ns is not None:
                frames.decode_until(time_ns=start_ns - 1)
            for frame in frames:
                yield deepcopy(frame) if copy else frame

        keyframe = None if start_ns is None else self._last_keyframe(start_ns)
        return self._read(read_frames, keyframe)

    def frame_at(
        self,
        *,
        time_ns: Optional[int] = None,
        frame_number: Optional[int] = None,
    ) -> Frame:
        """The state of the scenes after the last frame at or before the time
        or the frame number.

        Decoding goes on from the previous call when the target is after it,
        else starts from the last keyframe before the target. The returned
        frame is updated by the next call.

        Raises:
            ValueError: If not exactly one of time_ns and frame_number is
                given, or if the target is before the first frame.
        """
        if (time_ns is None) == (frame_number is None):
            raise ValueError("Expected either time_ns or frame_number.")

        by_time = time_ns is not None
        target = time_ns if by_time else frame_number
        keyframe = self._last_keyframe(time_ns, frame_number)
        state = self._cursor and self._cursor.decoded_frame
        if (
            state is None
            or (state.time_ns if by_time else state.frame_number) > target
            or (keyframe is not None and state.time_ns < keyframe.timestamp)
        ):
            if self._cursor is not None:
                self._close(self._cursor.reader)
            self._cursor = FrameDecoder(self._open(keyframe))

        frame = self._cursor.decode_until(time_ns, frame_number)
        if frame is None:
            raise ValueError(f"No frame at or before {target}.")
        return frame

    def transform_tracks(self) -> TransformTracks:
        """Reads the transforms of every game object over time, as arrays.

        The tracks store the local transforms as recorded, and give the local
        and world transforms of every transform at any time in a few
        milliseconds. Reading them is a pass over the whole record (seconds
        for long records of large scenes): keep the result.
        """
        return read_transform_tracks(self.filepath)

    @property
    def markers(self) -> Iterator[Marker]:
        return self._read(
            lambda reader: (
                Marker(marker.label, time_ns)
                for time_ns, marker in reader.samples(MarkerSample)
            )
        )

    @property
    def signals(self) -> Iterator[LslStreamSample]:
        """The LSL samples, in record order: ordered per stream, not across
        streams."""
        return self._read(read_lsl_samples)

    @property
    def input_actions(self) -> Iterator[InputAction]:
        return self._read(read_input_actions)

    def _last_keyframe(
        self, time_ns: Optional[int] = None, frame_number: Optional[int] = None
    ) -> Optional[Keyframe]:
        keyframes = self.metrics.keyframes if self.metrics else []
        return last_keyframe(keyframes, time_ns, frame_number)

    def _read(
        self,
        read: Callable[[SampleStreamReader], Iterator[T]],
        keyframe: Optional[Keyframe] = None,
    ) -> Iterator[T]:
        reader = self._open(keyframe)
        try:
            yield from read(reader)
        finally:
            self._close(reader)

    def _open(self, keyframe: Optional[Keyframe]) -> SampleStreamReader:
        offset = 0 if keyframe is None else keyframe.offset
        reader = SampleStreamReader.open(self.filepath, offset)
        self._readers.append(reader)
        return reader

    def _close(self, reader: SampleStreamReader):
        reader.close()
        self._readers.remove(reader)
