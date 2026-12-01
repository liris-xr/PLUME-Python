from plume.proxy.unity.frame import Frame
from plume.proxy.lsl.stream import LslStreamSample
from plume.proxy.unity.input_action import InputAction
from plume.proxy.record_metadata import RecordMetadata
from plume.proxy.common.marker import Marker

from plume.decoder.frame.frame_decoder import FrameDecoder
from plume.decoder.marker_decoder import MarkerDecoder
from plume.decoder.lsl_stream_decoder import LslStreamDecoder
from plume.decoder.input_action_decoder import InputActionDecoder
from plume.decoder.record_metadata_decoder import (
    decode_record_metadata,
    decode_record_metrics,
    last_keyframe,
)
from plume.decoder.transform_tracks import (
    TransformTracks,
    read_transform_tracks,
)
from plume.decoder.sample_stream_reader import (
    SampleStreamReader,
    find_message_type,
)
from plume.sample.record_pb2 import RecordMetrics

from google.protobuf.message import DecodeError, Message

from copy import deepcopy
from typing import Generator, Optional, Tuple, Type
from functools import cached_property


class RecordReader:
    def __init__(self, filepath: str):
        self.filepath = filepath

        self._decoders = []
        self._cursor: Optional[FrameDecoder] = None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

    def close(self):
        for decoder in self._decoders:
            decoder.close()

    @cached_property
    def metadata(self) -> RecordMetadata:
        return decode_record_metadata(self.filepath)

    @cached_property
    def metrics(self) -> Optional[RecordMetrics]:
        """The duration and keyframes of the record, from its .meta file, or
        None if it is missing or unreadable."""
        try:
            return decode_record_metrics(self.filepath)
        except (OSError, DecodeError):
            return None

    def transform_tracks(self) -> TransformTracks:
        """Reads the transforms of every game object over time, as arrays.

        The tracks store the local transforms as recorded, and give the local
        and world transforms of every transform at any time in a few
        milliseconds. Reading them is a pass over the whole record (seconds
        for long records of large scenes): keep the result.

        Returns:
            The tracks of every transform of the record.
        """
        return read_transform_tracks(self.filepath)

    def samples(
        self, *message_types: Type[Message]
    ) -> Generator[Tuple[Optional[int], Message], None, None]:
        """The samples of the record, as (time in ns, message), in record order.

        Timeless samples have no time. They are repeated at the start of each
        segment of the record, and read once. A sample of an unknown type is
        read as a google.protobuf.Any.

        Args:
            message_types: The types of the samples to read, all if none.
        """
        type_names = {t.DESCRIPTOR.full_name for t in message_types}
        timeless = set()
        reader = SampleStreamReader.open(self.filepath)
        self._decoders.append(reader)
        try:
            while (packed_sample := reader.read_next()) is not None:
                payload = packed_sample.payload
                type_name = payload.TypeName()
                if type_names and type_name not in type_names:
                    continue

                time_ns = None
                if packed_sample.HasField("timestamp"):
                    time_ns = packed_sample.timestamp
                elif (type_name, payload.value) in timeless:
                    continue
                else:
                    timeless.add((type_name, payload.value))

                message_type = find_message_type(type_name)
                if message_type is None:
                    yield time_ns, payload
                else:
                    yield time_ns, message_type.FromString(payload.value)
        finally:
            reader.close()
            self._decoders.remove(reader)

    @property
    def frames(self) -> Generator[Frame, None, None]:
        """The state of the scenes after each frame, in a single frame object
        updated at each step."""
        return self.frames_from()

    def frames_from(
        self, start_ns: Optional[int] = None, copy: bool = False
    ) -> Generator[Frame, None, None]:
        """The frames from the given time, decoded from the last keyframe before
        it.

        Args:
            start_ns: Time of the first frame, None for the first frame.
            copy: Whether each frame is a copy, to keep it after the next one.
        """
        frame_decoder = FrameDecoder(self.filepath, start_ns)
        self._decoders.append(frame_decoder)
        try:
            for frame in frame_decoder:
                yield deepcopy(frame) if copy else frame
        finally:
            frame_decoder.close()
            self._decoders.remove(frame_decoder)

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
        keyframe = last_keyframe(
            self.metrics.keyframes if self.metrics else [],
            time_ns,
            frame_number,
        )
        state = self._cursor and self._cursor.decoded_frame
        if (
            state is None
            or (state.time_ns if by_time else state.frame_number) > target
            or (keyframe is not None and state.time_ns < keyframe.timestamp)
        ):
            if self._cursor is not None:
                self._cursor.close()
                self._decoders.remove(self._cursor)
            self._cursor = FrameDecoder(
                self.filepath, keyframe and keyframe.timestamp
            )
            self._decoders.append(self._cursor)

        frame = self._cursor.decode_until(time_ns, frame_number)
        if frame is None:
            raise ValueError(f"No frame at or before {target}.")
        return frame

    @property
    def markers(self) -> Generator[Marker, None, None]:
        marker_decoder = MarkerDecoder(self.filepath)
        self._decoders.append(marker_decoder)
        try:
            for marker in marker_decoder:
                yield marker
        finally:
            marker_decoder.close()
            self._decoders.remove(marker_decoder)

    @property
    def signals(self) -> Generator[LslStreamSample, None, None]:
        """The LSL samples, in record order: ordered per stream, not across
        streams."""
        signal_decoder = LslStreamDecoder(self.filepath)
        self._decoders.append(signal_decoder)
        try:
            for signal in signal_decoder:
                yield signal
        finally:
            signal_decoder.close()
            self._decoders.remove(signal_decoder)

    @property
    def input_actions(self) -> Generator[InputAction, None, None]:
        input_action_decoder = InputActionDecoder(self.filepath)
        self._decoders.append(input_action_decoder)
        try:
            for input_action in input_action_decoder:
                yield input_action
        finally:
            input_action_decoder.close()
            self._decoders.remove(input_action_decoder)
