"""Builds synthetic records, as written by the recorder."""

import io

import lz4.frame
from delimited_protobuf import write as write_delimited

from google.protobuf.any_pb2 import Any
from google.protobuf.descriptor import FieldDescriptor

from plume.decoder.sample_stream_reader import find_message_type
from plume.sample.packed_sample_pb2 import PackedSample
from plume.sample.record_pb2 import Keyframe, RecordMetadata, RecordMetrics
from plume.sample.unity.frame_pb2 import Frame
from plume.sample.unity.game_object_pb2 import (
    GameObjectCreate,
    GameObjectUpdate,
)
from plume.sample.unity.identifiers_pb2 import (
    AssetDeclaration,
    AssetIdentifier,
    ComponentDeclaration,
    ComponentIdentifier,
    GameObjectDeclaration,
    GameObjectIdentifier,
)

# A component id holds the index of its game object above these bits, so that
# the declarations of the ids derive from them.
COMPONENT_INDEX_BITS = 16


def game_object(index):
    return GameObjectIdentifier(id=index)


def component(index, game_object_index=1):
    """A component other than a transform: index from 1."""
    return ComponentIdentifier(
        id=game_object_index << COMPONENT_INDEX_BITS | index
    )


def asset(index):
    return AssetIdentifier(id=index)


def guid(identifier):
    """The guid that the id is declared with in the written records."""
    if isinstance(identifier, GameObjectIdentifier):
        return f"00000000-0000-0000-0000-{identifier.id:012x}"
    if isinstance(identifier, AssetIdentifier):
        return f"00000000-0000-0000-0003-{identifier.id:012x}"
    game_object_index, index = divmod(identifier.id, 1 << COMPONENT_INDEX_BITS)
    if index == 0:
        return f"00000000-0000-0000-0001-{game_object_index:012x}"
    return f"00000000-0000-0000-0002-{index:012x}"


def declarations(identifier):
    """The declarations of an id, its game object's first for a component."""
    if isinstance(identifier, GameObjectIdentifier):
        return [
            GameObjectDeclaration(
                id=identifier.id,
                guid=guid(identifier),
                transform_guid=guid(transform(identifier.id)),
            )
        ]
    if isinstance(identifier, AssetIdentifier):
        return [AssetDeclaration(id=identifier.id, guid=guid(identifier))]
    owner = game_object(identifier.id >> COMPONENT_INDEX_BITS)
    return declarations(owner) + [
        ComponentDeclaration(
            id=identifier.id, guid=guid(identifier), game_object=owner
        )
    ]


def identifiers(message):
    """The ids that a message refers to, also inside the frame data."""
    if isinstance(
        message, (GameObjectIdentifier, ComponentIdentifier, AssetIdentifier)
    ):
        if message.id != 0:
            yield message
        return
    if isinstance(message, Any):
        message = find_message_type(message.TypeName()).FromString(
            message.value
        )
    for field, value in message.ListFields():
        if field.message_type is None:
            continue
        if field.label == FieldDescriptor.LABEL_REPEATED:
            for item in value:
                yield from identifiers(item)
        else:
            yield from identifiers(value)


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
    """The transform of a game object."""
    return ComponentIdentifier(id=index << COMPONENT_INDEX_BITS)


def segment(samples, declared=()):
    """An LZ4 frame of (message, timestamp) samples, after the declarations
    as timeless samples."""
    buffer = io.BytesIO()
    for message, timestamp in [*((d, None) for d in declared), *samples]:
        packed = PackedSample()
        if timestamp is not None:
            packed.timestamp = timestamp
        packed.payload.Pack(message)
        write_delimited(buffer, packed)
    return lz4.frame.compress(buffer.getvalue())


def write_record(path, segments):
    """Writes the record and its .meta, a keyframe starting each segment.

    As the recorder does, each id is declared once, at the start of the
    segment first using it.
    """
    keyframes = []
    declared = {}
    written = 0
    with open(path, "wb") as file:
        for samples in segments:
            for message, _ in samples:
                for identifier in identifiers(message):
                    for declaration in declarations(identifier):
                        declared[type(declaration), declaration.id] = (
                            declaration
                        )
            first_frame = next(m for m, _ in samples if isinstance(m, Frame))
            first_time = next(t for m, t in samples if m is first_frame)
            keyframes.append(
                Keyframe(
                    timestamp=first_time,
                    frame_number=first_frame.frame_number,
                    offset=file.tell(),
                )
            )
            file.write(segment(samples, list(declared.values())[written:]))
            written = len(declared)

    with open(str(path) + ".meta", "wb") as meta:
        write_delimited(meta, RecordMetadata(name="test"))
        write_delimited(meta, RecordMetrics(keyframes=keyframes))
