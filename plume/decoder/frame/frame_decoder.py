"""Decoding of the frames of a record into the state of its scenes."""

from __future__ import annotations

from typing import Iterator, Optional, Tuple
from warnings import warn

from google.protobuf.message import DecodeError

from plume.decoder.frame.decoders import get_decoder
from plume.decoder.frame.scene_graph import apply_sibling_indices
from plume.decoder.sample_stream_reader import SampleStreamReader
from plume.proxy.unity.frame import Frame
from plume.proxy.unity.xritk_interaction_collection import (
    XRITKInteractionCollection,
)
from plume.sample.unity.frame_pb2 import Frame as FrameSample


class FrameDecoder(Iterator[Frame]):
    """Decodes the frames read by a sample reader, as the state of the scenes
    after each.

    The same frame object is updated and returned at each step.
    """

    def __init__(self, reader: SampleStreamReader):
        self._frames = reader.samples(FrameSample)
        # Read but not decoded yet: the frame after the target of decode_until.
        self._next: Optional[Tuple[int, FrameSample]] = None
        self._frame = Frame(reader.declarations)
        self._decoded_any = False

    def __next__(self) -> Frame:
        if self._peek() is None:
            raise StopIteration
        self._decode_next()
        return self._frame

    def decode_until(
        self, time_ns: Optional[int] = None, frame_number: Optional[int] = None
    ) -> Optional[Frame]:
        """Decodes the frames up to the time or the frame number, included.

        Returns:
            The state after the last decoded frame, or None if no frame was
            decoded yet.
        """
        while (next_frame := self._peek()) is not None:
            next_time_ns, frame_sample = next_frame
            if (time_ns is not None and next_time_ns > time_ns) or (
                frame_number is not None
                and frame_sample.frame_number > frame_number
            ):
                break
            self._decode_next()
        return self.decoded_frame

    @property
    def decoded_frame(self) -> Optional[Frame]:
        """The state after the last decoded frame, or None if none was."""
        return self._frame if self._decoded_any else None

    def _peek(self) -> Optional[Tuple[int, FrameSample]]:
        if self._next is None:
            self._next = next(self._frames, None)
        return self._next

    def _decode_next(self):
        time_ns, frame_sample = self._next
        self._next = None
        decode_frame(self._frame, frame_sample, time_ns)
        self._decoded_any = True


def decode_frame(frame: Frame, frame_sample: FrameSample, time_ns: int):
    """Applies the samples of a recorded frame to the state of the frame."""
    frame._frame_number = frame_sample.frame_number
    frame._time_ns = time_ns
    frame._events.clear()
    frame._xritk_interactions = XRITKInteractionCollection()

    for data in frame_sample.data:
        decoder = get_decoder(data.TypeName())
        if decoder is None:
            continue
        message_type, decode = decoder
        try:
            decode(frame, message_type.FromString(data.value))
        except (DecodeError, ValueError) as e:
            # Corrupt data, or an enum value unknown to this version.
            warn(f"Unable to decode {data.TypeName()} ({e!r}). Skipping.")

    apply_sibling_indices(frame)
