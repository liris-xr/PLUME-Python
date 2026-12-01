import io

import lz4.frame
import pytest
from delimited_protobuf import write as write_delimited

from plume.decoder.record_reader import RecordReader
from plume.sample.packed_sample_pb2 import PackedSample
from plume.sample.record_pb2 import Keyframe, RecordMetadata, RecordMetrics
from plume.sample.unity.frame_pb2 import Frame
from plume.sample.unity.game_object_pb2 import (
    GameObjectCreate,
    GameObjectDestroy,
    GameObjectUpdate,
)
from plume.sample.unity.identifiers_pb2 import (
    ComponentIdentifier,
    GameObjectIdentifier,
    SceneIdentifier,
)
from plume.sample.unity.scene_pb2 import LoadScene, UnloadScene
from plume.sample.unity.transform_pb2 import TransformUpdate

SCENE = SceneIdentifier(
    guid="00000000-0000-0000-0000-00000000000a", name="Main", runtime_id=7
)
OTHER_INSTANCE = SceneIdentifier(
    guid="00000000-0000-0000-0000-00000000000a", name="Main", runtime_id=8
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


def test_game_objects_follow_their_scene_and_are_destroyed(tmp_path):
    path = tmp_path / "record.plm"
    write_record(
        path,
        [
            [
                (
                    frame(1, LoadScene(scene=SCENE), *created(1, SCENE, "a")),
                    10,
                ),
                (frame(2, LoadScene(scene=OTHER_INSTANCE)), 20),
                (
                    frame(
                        3,
                        GameObjectUpdate(
                            id=game_object(1), scene=OTHER_INSTANCE
                        ),
                    ),
                    30,
                ),
                (frame(4, GameObjectDestroy(id=game_object(1))), 40),
            ]
        ],
    )

    with RecordReader(str(path)) as reader:
        states = [
            (
                [g.name for g in f.game_objects],
                [len(s.game_objects) for s in f.scenes],
            )
            for f in reader.frames
        ]

    assert states == [
        (["a"], [1]),
        (["a"], [1, 0]),
        (["a"], [0, 1]),
        ([], [0, 0]),
    ]


def test_unloading_a_scene_destroys_its_game_objects(tmp_path):
    path = tmp_path / "record.plm"
    write_record(
        path,
        [
            [
                (
                    frame(1, LoadScene(scene=SCENE), *created(1, SCENE, "a")),
                    10,
                ),
                (frame(2, UnloadScene(scene=SCENE)), 20),
            ]
        ],
    )

    with RecordReader(str(path)) as reader:
        last = list(reader.frames_from(copy=True))[-1]

    assert len(last.game_objects) == 0 and len(last.scenes) == 0


def test_seeking_from_a_keyframe_gives_the_state_of_a_full_read(tmp_path):
    path = tmp_path / "record.plm"
    write_record(
        path,
        [
            [
                (
                    frame(
                        1,
                        LoadScene(scene=SCENE),
                        *created(1, SCENE, "a"),
                        keyframe=True,
                    ),
                    10,
                ),
                (frame(2, *created(2, SCENE, "b")), 20),
            ],
            [
                # The keyframe recreates every live object.
                (
                    frame(
                        3,
                        LoadScene(scene=SCENE),
                        *created(1, SCENE, "a"),
                        *created(2, SCENE, "b"),
                        keyframe=True,
                    ),
                    30,
                ),
                (frame(4, GameObjectDestroy(id=game_object(1))), 40),
            ],
        ],
    )

    def names_by_time(frames):
        return [
            (f.time_ns, sorted(g.name for g in f.game_objects)) for f in frames
        ]

    with RecordReader(str(path)) as reader:
        full = names_by_time(reader.frames_from(copy=True))
        sought = names_by_time(reader.frames_from(start_ns=35, copy=True))

    assert full == [
        (10, ["a"]),
        (20, ["a", "b"]),
        (30, ["a", "b"]),
        (40, ["b"]),
    ]
    assert sought == [(40, ["b"])]


# Only moved transforms record their index: their siblings shift as in Unity.
def test_moved_transforms_keep_the_recorded_sibling_order(tmp_path):
    parent_and_children = created(10, SCENE, "parent")
    for i, name in enumerate("abcde", start=1):
        parent_and_children += created(i, SCENE, name)
        parent_and_children.append(
            TransformUpdate(
                component=transform(i),
                parent_transform=transform(10),
                sibling_idx=i - 1,
            )
        )

    path = tmp_path / "record.plm"
    write_record(
        path,
        [
            [
                (frame(1, LoadScene(scene=SCENE), *parent_and_children), 10),
                # a then b set as last siblings.
                (
                    frame(
                        2,
                        TransformUpdate(component=transform(1), sibling_idx=3),
                        TransformUpdate(component=transform(2), sibling_idx=4),
                    ),
                    20,
                ),
                (frame(3, GameObjectDestroy(id=game_object(1))), 30),
            ]
        ],
    )

    def children(state):
        parent = state.game_objects.with_guid(game_object(10).guid).transform
        return [(c.game_object.name, c.sibling_index) for c in parent.children]

    with RecordReader(str(path)) as reader:
        states = [children(s) for s in reader.frames_from(copy=True)]

    assert states == [
        [("a", 0), ("b", 1), ("c", 2), ("d", 3), ("e", 4)],
        [("c", 0), ("d", 1), ("e", 2), ("a", 3), ("b", 4)],
        [("c", 0), ("d", 1), ("e", 2), ("b", 3)],
    ]


def test_seeking_with_an_unreadable_meta_decodes_from_the_start(tmp_path):
    path = tmp_path / "record.plm"
    write_record(
        path,
        [[(frame(1, LoadScene(scene=SCENE), *created(1, SCENE, "a")), 10)]],
    )
    with open(str(path) + ".meta", "r+b") as meta:
        meta.write(bytes([0xFF, 0xFF, 0xFF]))

    with pytest.warns(UserWarning, match="Unreadable .meta"):
        with RecordReader(str(path)) as reader:
            frames = list(reader.frames_from(start_ns=10, copy=True))

    assert [f.time_ns for f in frames] == [10]
