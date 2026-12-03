from types import SimpleNamespace
from uuid import UUID

import numpy as np
import pandas as pd
import pytest

import plume
from plume.objects import select
from plume.sample.common.quaternion_pb2 import Quaternion
from plume.sample.common.vector3_pb2 import Vector3
from plume.sample.unity.game_object_pb2 import GameObjectDestroy
from plume.sample.unity.transform_pb2 import TransformUpdate
from records import created, frame, game_object, transform, write_record

S = 1_000_000_000
HALF_TURN_ABOUT_Y = Quaternion(y=1, w=0)


def entity(path, guid=1, tag="Untagged", components=("Transform",)):
    return SimpleNamespace(
        path=path, guid=UUID(int=guid), tag=tag, components=components
    )


ENTITIES = [
    entity("XR Origin/Camera Offset/Head", 1, tag="Player"),
    entity("XR Origin/Camera Offset/Left Hand", 2),
    entity("Room/Head", 3, components=("Transform", "Light")),
    entity("Room/Lamp", 4, components=("Transform", "Light")),
]


@pytest.mark.parametrize(
    "query, guids",
    [
        ("Head", [1, 3]),
        ("Camera Offset/Head", [1]),
        ("/Room/Head", [3]),
        ("/Camera Offset/Head", []),
        ("* Hand", [2]),
        ("/XR Origin/**", [1, 2]),
        ("/XR Origin/**/Head", [1]),
        ("Room/*", [3, 4]),
        (str(UUID(int=4)), [4]),
    ],
)
def test_queries_select_by_name_path_glob_or_guid(query, guids):
    assert [e.guid.int for e in select(ENTITIES, query)] == guids


def test_queries_select_by_tag():
    assert [e.guid.int for e in select(ENTITIES, tag="Player")] == [1]
    assert [e.guid.int for e in select(ENTITIES, "Head", tag="Untagged")] == [3]


def test_snapshots_select_objects_and_give_the_scene_layout():
    record = plume.load("tests/data/record.plm")
    frame = record.at(20)
    layout = frame.to_df().set_index("guid")
    camera = record.object("Main Camera")

    assert frame.object(camera.guid).path == camera.path
    assert [o.name for o in record.objects(component="Light")] == [
        "Directional Light"
    ]
    assert [g.name for g in frame.objects(component="Light")] == [
        "Directional Light"
    ]
    assert frame.object("Directional Light").component("Light").intensity == 1e5
    np.testing.assert_allclose(
        layout.loc[camera.guid, ["x", "y", "z", "qx", "qy", "qz", "qw"]].astype(float),
        camera.trajectory().loc[frame.time],
        atol=1e-4,
    )


@pytest.fixture
def record(tmp_path):
    """A parent at x = 1 turned half about y at 2 s, its child at x = 1 from
    it, and a box destroyed at 3 s."""
    path = tmp_path / "record.plm"
    write_record(
        path,
        [
            [
                (
                    frame(
                        1,
                        *created(1, None, "Parent"),
                        TransformUpdate(
                            component=transform(1), local_position=Vector3(x=1)
                        ),
                        *created(2, None, "Child"),
                        TransformUpdate(
                            component=transform(2),
                            parent_transform=transform(1),
                            local_position=Vector3(x=1),
                        ),
                        *created(3, None, "Box"),
                    ),
                    1 * S,
                ),
                (
                    frame(
                        2,
                        TransformUpdate(
                            component=transform(1),
                            local_rotation=HALF_TURN_ABOUT_Y,
                        ),
                    ),
                    2 * S,
                ),
                (frame(3, GameObjectDestroy(id=game_object(3))), 3 * S),
                (frame(4), 4 * S),
            ]
        ],
    )
    return plume.load(path)


def test_objects_have_paths_and_lifetimes(record):
    child = record.object("Parent/Child")
    box = record.object("Box")

    assert (child.path, child.created, child.destroyed) == ("Parent/Child", 1, None)
    assert (box.created, box.destroyed) == (1, 3)
    assert [o.name for o in record.between(3.5).objects()] == ["Parent", "Child"]


def test_object_errors_name_the_candidates(record):
    with pytest.raises(plume.ObjectNotFound, match="Child"):
        record.object("Chlid")
    with pytest.raises(plume.AmbiguousObject, match="Parent/Child"):
        record.object("*")


def test_trajectories_compose_the_hierarchy(record):
    child = record.object("Child")

    world = child.trajectory()
    local = child.trajectory(local=True)

    assert list(world.index) == [1, 2, 3, 4]
    np.testing.assert_allclose(world.loc[1, ["x", "y", "z"]], [2, 0, 0])
    np.testing.assert_allclose(world.loc[2, ["x", "y", "z"]], [0, 0, 0], atol=1e-6)
    np.testing.assert_allclose(world.loc[2, ["qy", "qw"]], [1, 0])
    np.testing.assert_allclose(local.loc[2, ["x", "y", "z"]], [1, 0, 0])


def test_trajectories_at_a_rate_and_in_a_window(record):
    trajectory = record.between(1.5, 3).object("Child").trajectory(rate=2)

    assert list(trajectory.index) == [1.5, 2, 2.5, 3]


def test_distances(record):
    distance = record.object("Child").distance_to("Box")

    assert list(distance.index) == [1, 2]
    np.testing.assert_allclose(distance, [2, 0], atol=1e-6)


def test_intervals_of_runs():
    inside = pd.Series(
        [False, True, True, False, True], index=[0, 1, 2, 3, 4], dtype=bool
    )
    looked_at = pd.Series(["a", "a", None, "b", "b"], index=[0, 1, 2, 3, 4])

    assert plume.intervals(inside).to_dict("list") == {
        "start": [1, 4],
        "end": [3, 4],
        "duration": [2, 0],
    }
    assert plume.intervals(looked_at).to_dict("list") == {
        "start": [0, 3],
        "end": [2, 4],
        "duration": [2, 1],
        "value": ["a", "b"],
    }
    assert list(plume.intervals(looked_at[:0]).columns) == [
        "start",
        "end",
        "duration",
        "value",
    ]
    assert "value" not in plume.intervals(inside[:0])


def test_objects_created_again_have_a_lifetime_each(tmp_path):
    path = tmp_path / "record.plm"
    write_record(
        path,
        [
            [
                (frame(1, *created(1, None, "Ball")), 1 * S),
                (frame(2, GameObjectDestroy(id=game_object(1))), 2 * S),
                (
                    frame(
                        3,
                        *created(1, None, "Ball"),
                        TransformUpdate(
                            component=transform(1), local_position=Vector3(x=5)
                        ),
                    ),
                    3 * S,
                ),
                (frame(4), 4 * S),
            ]
        ],
    )
    record = plume.load(path)

    first, second = record.objects("Ball")
    assert (first.created, first.destroyed) == (1, 2)
    assert (second.created, second.destroyed) == (3, None)
    with pytest.raises(plume.AmbiguousObject):
        record.object("Ball")
    assert list(first.trajectory().x) == [0]
    assert list(second.trajectory().x) == [5, 5]
    assert record.between(3.5).object("Ball").created == 3


def test_world_rotations_ignore_the_scales_of_the_ancestors(tmp_path):
    """A child turned about z under a parent turned about z and stretched
    along x: its world matrix is skewed, its rotation is not."""
    path = tmp_path / "record.plm"
    eighth_turn_about_z = Quaternion(z=np.sin(np.pi / 8), w=np.cos(np.pi / 8))
    write_record(
        path,
        [
            [
                (
                    frame(
                        1,
                        *created(1, None, "Parent"),
                        TransformUpdate(
                            component=transform(1),
                            local_rotation=eighth_turn_about_z,
                            local_scale=Vector3(x=2, y=1, z=1),
                        ),
                        *created(2, None, "Child"),
                        TransformUpdate(
                            component=transform(2),
                            parent_transform=transform(1),
                            local_rotation=eighth_turn_about_z,
                        ),
                    ),
                    1 * S,
                ),
            ]
        ],
    )
    record = plume.load(path)

    snapshot = record.at(1).object("Child").transform.world_rotation.numpy()
    trajectory = record.object("Child").trajectory()
    expected = trajectory[["qx", "qy", "qz", "qw"]].iloc[0].to_numpy()
    assert abs(np.dot(snapshot, expected)) == pytest.approx(1, abs=1e-6)
    np.testing.assert_allclose(abs(expected[2]), np.sqrt(0.5), atol=1e-6)
