from __future__ import annotations

import importlib
import io
from pathlib import Path
from typing import Union, Type, TypeVar, Optional, Sequence, Tuple
from delimited_protobuf import read as _read_delimited
from plume.sample import packed_sample_pb2
from google.protobuf.message import Message
from google.protobuf import descriptor_pool, message_factory
from warnings import warn

import lz4.frame


def _import_all_sample_modules():
    """Registers every sample type, so that any recorded type resolves."""
    package_root = Path(__file__).parents[1]
    for path in (package_root / "sample").rglob("*_pb2.py"):
        module = path.relative_to(package_root).with_suffix("")
        importlib.import_module(".".join(("plume",) + module.parts))


_import_all_sample_modules()


def find_message_type(type_name: str) -> Optional[Type[Message]]:
    """Returns the class of a recorded type, or None if it is unknown."""
    try:
        return message_factory.GetMessageClass(
            descriptor_pool.Default().FindMessageTypeByName(type_name)
        )
    except KeyError:
        return None


LZ4_MAGIC_NUMBER = bytes.fromhex("184d2204")

T = TypeVar("T", bound=Message)


class SampleStreamReader:
    """Reads the samples of a record from the current position of a stream.

    A compressed record is a sequence of LZ4 frames, decoded one after the
    other.
    """

    def __init__(self, stream: Union[io.RawIOBase, io.BufferedIOBase]):
        assert isinstance(
            stream, (io.RawIOBase, io.BufferedIOBase)
        ), "Expected a binary stream"

        prev_pos = stream.tell()
        magic_number = stream.read(4)[::-1]
        stream.seek(prev_pos)

        self._file = stream
        self._unknown_type_names = set()

        if magic_number == LZ4_MAGIC_NUMBER:
            self._stream = lz4.frame.LZ4FrameFile(stream)
        else:
            self._stream = stream

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

    def read_next(self) -> packed_sample_pb2.PackedSample:
        try:
            packed_sample = _read_delimited(
                self._stream, packed_sample_pb2.PackedSample
            )
        except EOFError:
            return None
        return packed_sample

    def parse_next(
        self, type_filter: Optional[Union[Type[T], Sequence[Type[T]]]] = None
    ) -> Tuple[T, Optional[int]]:
        """
        Parse the next sample of the given type from the stream.

        Args:
            type_filter: The type of the sample to parse. If None, any sample will be parsed.

        Returns:
            A tuple containing the parsed sample and an optional timestamp of the sample in nanoseconds.
        """

        while True:
            packed_sample = self.read_next()

            if packed_sample is None:
                return None, None

            if type_filter is not None:
                expected_type_names = (
                    [t.DESCRIPTOR.full_name for t in type_filter]
                    if isinstance(type_filter, Sequence)
                    else [type_filter.DESCRIPTOR.full_name]
                )

                if packed_sample.payload.TypeName() not in expected_type_names:
                    continue

            type_name = packed_sample.payload.TypeName()
            message_type = find_message_type(type_name)
            if message_type is None:
                if type_name not in self._unknown_type_names:
                    self._unknown_type_names.add(type_name)
                    warn(f"Unknown sample type {type_name}. Skipping.")
                continue

            return message_type.FromString(packed_sample.payload.value), (
                packed_sample.timestamp
                if packed_sample.HasField("timestamp")
                else None
            )

    @staticmethod
    def open(file: str, offset: int = 0) -> SampleStreamReader:
        """Opens a record file at the given offset, e.g. of a keyframe."""
        stream = io.open(file, "rb")
        stream.seek(offset)
        return SampleStreamReader(stream)

    def close(self):
        # Closing the LZ4 reader leaves the file it reads open.
        self._stream.close()
        self._file.close()
