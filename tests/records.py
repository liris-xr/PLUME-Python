"""Builds synthetic records, as written by the recorder."""

import io

import lz4.frame
from delimited_protobuf import write as write_delimited

from plume.sample.packed_sample_pb2 import PackedSample
from plume.sample.record_pb2 import Keyframe, RecordMetadata, RecordMetrics
from plume.sample.unity.frame_pb2 import Frame
from plume.sample.unity.game_object_pb2 import (
    GameObjectCreate,
    GameObjectUpdate,
)
from plume.sample.unity.identifiers_pb2 import (
    ComponentIdentifier,
    GameObjectIdentifier,
)


def game_object(index):
    return GameObjectIdentifier(
        guid=f"00000000-0000-0000-0000-{index:012x}",
        transform_guid=f"00000000-0000-0000-0001-{index:012x}",
    )


def frame(number, *data, keyframe=False):
    sample = Frame(frame_number=number, keyframe=keyframe)
    for message in data:
        sample.data.add().Pack(message)
    return sample


def created(index, scene, name):
    return [
        GameObjectCreate(id=game_object(index)),
        GameObjectUpdate(id=game_object(index), name=name, scene=scene),
    ]


def transform(index):
    return ComponentIdentifier(
        guid=game_object(index).transform_guid, game_object=game_object(index)
    )


def segment(samples):
    """An LZ4 frame of (message, timestamp) samples."""
    buffer = io.BytesIO()
    for message, timestamp in samples:
        packed = PackedSample(timestamp=timestamp)
        packed.payload.Pack(message)
        write_delimited(buffer, packed)
    return lz4.frame.compress(buffer.getvalue())


def write_record(path, segments):
    """Writes the record and its .meta, a keyframe starting each segment."""
    keyframes = []
    with open(path, "wb") as file:
        for samples in segments:
            first_frame = next(m for m, _ in samples if isinstance(m, Frame))
            first_time = next(t for m, t in samples if m is first_frame)
            keyframes.append(
                Keyframe(
                    timestamp=first_time,
                    frame_number=first_frame.frame_number,
                    offset=file.tell(),
                )
            )
            file.write(segment(samples))

    with open(str(path) + ".meta", "wb") as meta:
        write_delimited(meta, RecordMetadata(name="test"))
        write_delimited(meta, RecordMetrics(keyframes=keyframes))
