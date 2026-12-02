from copy import deepcopy
import pytest

import plume
from plume.sample.unity.game_object_pb2 import (
    GameObjectDestroy,
    GameObjectUpdate,
)
from plume.sample.unity.identifiers_pb2 import SceneIdentifier
from plume.sample.unity.scene_pb2 import LoadScene, UnloadScene
from plume.sample.unity.transform_pb2 import TransformUpdate
from records import (
    created,
    frame,
    game_object,
    guid,
    transform,
    write_record,
)

SCENE = SceneIdentifier(
    guid="00000000-0000-0000-0000-00000000000a", name="Main", runtime_id=7
)
OTHER_INSTANCE = SceneIdentifier(
    guid="00000000-0000-0000-0000-00000000000a", name="Main", runtime_id=8
)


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

    reader = plume.load(str(path))
    states = [
        (
            [g.name for g in f.game_objects],
            [len(s.game_objects) for s in f.scenes],
        )
        for f in reader.frames()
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

    reader = plume.load(str(path))
    last = list([deepcopy(f) for f in reader.frames()])[-1]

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
            (round(f.time * 1e9), sorted(g.name for g in f.game_objects))
            for f in frames
        ]

    reader = plume.load(str(path))
    full = names_by_time([deepcopy(f) for f in reader.frames()])
    sought = names_by_time([deepcopy(f) for f in reader.frames(start=35 / 1e9)])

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
        parent = state.game_objects.with_guid(guid(game_object(10))).transform
        return [(c.game_object.name, c.sibling_index) for c in parent.children]

    reader = plume.load(str(path))
    states = [children(s) for s in [deepcopy(f) for f in reader.frames()]]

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
        reader = plume.load(str(path))
        frames = list([deepcopy(f) for f in reader.frames(start=10 / 1e9)])

    assert [f.time for f in frames] == [10 / 1e9]
