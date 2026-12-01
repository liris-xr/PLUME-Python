import numpy as np

from plume.decoder.record_reader import RecordReader
from plume.decoder.transform_tracks import hierarchy_depths
from plume.proxy.unity.component.transform import trs_matrices
from plume.sample.common.vector3_pb2 import Vector3
from plume.sample.unity.game_object_pb2 import GameObjectDestroy
from plume.sample.unity.transform_pb2 import TransformUpdate
from records import created, frame, game_object, transform, write_record


def test_world_matrices_are_those_of_the_proxies():
    with RecordReader("tests/data/record.plm") as reader:
        tracks = reader.transform_tracks()
        index = {guid: i for i, guid in enumerate(tracks.guids)}
        times = [f.time_ns for f in reader.frames]
        for time_ns in times[::500] + [times[-1]]:
            state = reader.frame_at(time_ns=time_ns)
            world = tracks.world_matrices_at(time_ns)
            alive = tracks.local_at(time_ns).alive
            transforms = [g.transform for g in state.game_objects]

            assert {tracks.guids[i] for i in np.flatnonzero(alive)} == {
                t.guid for t in transforms
            }
            for t in transforms:
                np.testing.assert_allclose(
                    world[index[t.guid]], t.world_matrix, atol=1e-4
                )


def test_destroyed_transforms_are_not_alive(tmp_path):
    path = tmp_path / "record.plm"
    write_record(
        path,
        [
            [
                (
                    frame(
                        1,
                        *created(1, None, "parent"),
                        *created(2, None, "child"),
                        TransformUpdate(
                            component=transform(2),
                            parent_transform=transform(1),
                            local_position=Vector3(x=1),
                        ),
                    ),
                    10,
                ),
                (frame(2, GameObjectDestroy(id=game_object(2))), 20),
            ]
        ],
    )

    with RecordReader(str(path)) as reader:
        tracks = reader.transform_tracks()

    assert tracks.names == ["parent", "child"]
    local = tracks.local_at(15)
    assert list(local.alive) == [True, True]
    assert list(local.parent) == [-1, 0]
    assert list(tracks.local_at(20).alive) == [True, False]
    assert list(tracks.local_at(5).alive) == [False, False]
    np.testing.assert_allclose(tracks.world_matrices_at(15)[1, :3, 3], [1, 0, 0])


def test_trs_matrices_translate_rotate_then_scale():
    quarter_turn_about_z = [0, 0, np.sqrt(0.5), np.sqrt(0.5)]

    [matrix] = trs_matrices(
        np.array([[1.0, 2, 3]]),
        np.array([quarter_turn_about_z]),
        np.array([[2.0, 1, 1]]),
    )

    np.testing.assert_allclose(matrix @ [1, 0, 0, 1], [1, 4, 3, 1], atol=1e-9)


def test_hierarchy_depths():
    assert list(hierarchy_depths(np.array([-1, 0, 1, 0, -1]))) == [
        0,
        1,
        2,
        1,
        0,
    ]
