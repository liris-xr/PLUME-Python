"""Reading of the samples of a record file."""

from __future__ import annotations

import functools
import importlib
import io
import sys
from collections.abc import Iterator
from pathlib import Path

import lz4.frame
from delimited_protobuf import read as read_delimited
from google.protobuf import descriptor_pool, message_factory
from google.protobuf.message import Message

from plume.decoder.declarations import IDENTIFIER_TYPES, Declarations
from plume.sample.packed_sample_pb2 import PackedSample
from plume.sample.unity.frame_pb2 import Frame as FrameSample

LZ4_MAGIC_NUMBER = bytes.fromhex("184d2204")
DECLARATION_TYPES = {t.DESCRIPTOR.full_name: t for t in IDENTIFIER_TYPES}


def _import_all_sample_modules():
    """Registers every sample type, so that any recorded type resolves."""
    package_root = Path(__file__).parents[1]
    for path in (package_root / "sample").rglob("*_pb2.py"):
        module = path.relative_to(package_root).with_suffix("")
        importlib.import_module(".".join(("plume", *module.parts)))


_import_all_sample_modules()


@functools.cache
def all_message_types() -> tuple[type[Message], ...]:
    """Returns the classes of every recorded type."""
    return tuple(
        message_factory.GetMessageClass(descriptor)
        for name, module in list(sys.modules.items())
        if name.startswith("plume.sample.") and name.endswith("_pb2")
        for descriptor in module.DESCRIPTOR.message_types_by_name.values()
    )


@functools.cache
def find_message_type(type_name: str) -> type[Message] | None:
    """Returns the class of a recorded type, or None if it is unknown."""
    try:
        return message_factory.GetMessageClass(
            descriptor_pool.Default().FindMessageTypeByName(type_name)
        )
    except KeyError:
        return None


class SampleStreamReader:
    """Reads the samples of a record from a position of its file.

    A compressed record is a sequence of LZ4 frames, decoded one after the
    other.

    Attributes:
        declarations: The declarations read so far, resolving the ids of the
            samples read.
    """

    def __init__(self, file: io.BufferedIOBase):
        position = file.tell()
        is_compressed = file.read(4)[::-1] == LZ4_MAGIC_NUMBER
        file.seek(position)
        self._file = file
        self._stream = lz4.frame.LZ4FrameFile(file) if is_compressed else file
        self.declarations = Declarations()

    @staticmethod
    def open(filepath: str, offset: int = 0) -> SampleStreamReader:
        """Opens a record file at the given offset, e.g. of a keyframe."""
        file = open(filepath, "rb")
        try:
            file.seek(offset)
            return SampleStreamReader(file)
        except BaseException:
            file.close()
            raise

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

    def close(self):
        # Closing the LZ4 reader leaves the file it reads open.
        self._stream.close()
        self._file.close()

    def samples(
        self, *message_types: type[Message]
    ) -> Iterator[tuple[int | None, Message]]:
        """Reads the samples, as (time in ns, message).

        Timeless samples have no time. Except the declarations, written once,
        they are repeated at the start of each segment of the record, and
        read once. A sample of an unknown type is read as a
        google.protobuf.Any.

        Args:
            message_types: The types of the samples to read, all if none.
        """
        type_names = {t.DESCRIPTOR.full_name for t in message_types}
        timeless = set()
        for packed_sample in self._packed_samples():
            payload = packed_sample.payload
            type_name = payload.TypeName()
            # Even when not read: the samples read refer to their ids.
            declaration_type = DECLARATION_TYPES.get(type_name)
            if declaration_type is not None:
                self.declarations.add(
                    declaration_type.FromString(payload.value)
                )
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

    def timestamps(self) -> Iterator[int]:
        """Reads the times in ns of the timed samples, without decoding
        them."""
        for packed_sample in self._packed_samples():
            if packed_sample.HasField("timestamp"):
                yield packed_sample.timestamp

    def _packed_samples(self) -> Iterator[PackedSample]:
        while True:
            # None at the end of the file, EOFError in a truncated sample.
            try:
                packed_sample = read_delimited(self._stream, PackedSample)
            except EOFError:
                return
            if packed_sample is None:
                return
            yield packed_sample

    def items(
        self, *message_types: type[Message]
    ) -> Iterator[tuple[int | None, Message]]:
        """Reads the samples of the given types, also inside the frames, as
        (time in ns, message).

        Only the samples of the given types are decoded.
        """
        types_by_name = {t.DESCRIPTOR.full_name: t for t in message_types}
        for time_ns, sample in self.samples(FrameSample, *message_types):
            if not isinstance(sample, FrameSample):
                yield time_ns, sample
                continue
            for item in sample.data:
                message_type = types_by_name.get(item.TypeName())
                if message_type is not None:
                    yield time_ns, message_type.FromString(item.value)
