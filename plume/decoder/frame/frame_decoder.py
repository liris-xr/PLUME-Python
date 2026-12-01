from __future__ import annotations

from typing import Iterator, Optional, Tuple
from warnings import warn

from plume.decoder.frame.decoders import get_decoder
from plume.decoder.frame.scene_graph import apply_sibling_indices
from plume.decoder.record_metadata_decoder import find_keyframe_offset
from plume.decoder.sample_stream_reader import SampleStreamReader
from plume.proxy.unity.frame import Frame
from plume.sample.unity.frame_pb2 import Frame as FrameSample


class FrameDecoder(Iterator[Frame]):
    """Decodes the frames of a record, as the state of the scenes after each.

    The same frame object is updated and returned at each step.
    """

    _stream_reader: SampleStreamReader
    _decoded_frame: Frame
    # Read but not decoded yet: the frame after the target of decode_until.
    _next_sample: Optional[Tuple[Optional[FrameSample], Optional[int]]]
    _decoded_any: bool

    def __init__(self, filepath: str, start_ns: Optional[int] = None):
        """
        Args:
            filepath: The record file.
            start_ns: Time of the first frame to return. Decoding starts from
                the last keyframe before it, when the record has keyframes.
        """
        self._filepath = filepath
        self._start_ns = start_ns
        offset = (
            0 if start_ns is None else find_keyframe_offset(filepath, start_ns)
        )
        self._stream_reader = SampleStreamReader.open(self._filepath, offset)
        self._decoded_frame = Frame()
        self._next_sample = None
        self._decoded_any = False

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

    def close(self):
        self._stream_reader.close()

    def __next__(self) -> Frame:
        while True:
            frame_sample, time_ns = self._peek()

            if frame_sample is None:
                raise StopIteration

            self._decode_next()

            # Frames before the start only build the state.
            if self._start_ns is None or time_ns >= self._start_ns:
                return self._decoded_frame

    def decode_until(
        self, time_ns: Optional[int] = None, frame_number: Optional[int] = None
    ) -> Optional[Frame]:
        """Decodes the frames up to the time or the frame number, included.

        Returns:
            The state after the last decoded frame, or None if no frame was
            decoded yet.
        """
        while True:
            frame_sample, frame_time_ns = self._peek()
            if (
                frame_sample is None
                or (time_ns is not None and frame_time_ns > time_ns)
                or (
                    frame_number is not None
                    and frame_sample.frame_number > frame_number
                )
            ):
                return self.decoded_frame
            self._decode_next()

    @property
    def decoded_frame(self) -> Optional[Frame]:
        """The state after the last decoded frame, or None if none was."""
        return self._decoded_frame if self._decoded_any else None

    def _peek(self) -> Tuple[Optional[FrameSample], Optional[int]]:
        if self._next_sample is None:
            self._next_sample = self._stream_reader.parse_next(FrameSample)
        return self._next_sample

    def _decode_next(self):
        frame_sample, time_ns = self._peek()
        self._next_sample = None
        decode_frame(self._decoded_frame, frame_sample, time_ns)
        self._decoded_any = True


def decode_frame(frame: Frame, frame_sample: FrameSample, time_ns: int):
    """Applies the samples of a recorded frame to the state of the frame."""
    frame._frame_number = frame_sample.frame_number
    frame._time_ns = time_ns
    frame._events.clear()
    frame._xritk_interactions._clear()

    for data in frame_sample.data:
        decoder = get_decoder(data.type_url)
        if decoder is None:
            continue
        message_type, decode = decoder
        try:
            decode(frame, message_type.FromString(data.value))
        except Exception as e:
            warn(f"Unable to decode {data.TypeName()} ({e!r}). Skipping.")

    apply_sibling_indices(frame)
