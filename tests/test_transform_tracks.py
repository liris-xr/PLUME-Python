import numpy as np

import plume
from plume.proxy.common.quaternion import rotation_matrices
from plume.proxy.unity.component.transform import trs_matrices


def test_trajectories_are_the_world_transforms_of_the_states():
    record = plume.load("tests/data/record.plm")
    trajectories = {o.guid: o.trajectory() for o in record.objects()}
    times = [f.time_ns / 1e9 for f in record.frames()]
    for time in times[::500] + [times[-1]]:
        state = record.at(time)
        objects = record.between(time, time).objects()

        assert {o.guid for o in objects} == {
            g.guid for g in state.game_objects
        }
        for game_object in state.game_objects:
            pose = trajectories[game_object.guid].loc[time]
            world = game_object.transform.world_matrix
            np.testing.assert_allclose(
                pose[["x", "y", "z"]], world[:3, 3], atol=1e-4
            )
            np.testing.assert_allclose(
                rotation_matrices([pose[["qx", "qy", "qz", "qw"]]])[0],
                world[:3, :3] / np.linalg.norm(world[:3, :3], axis=0),
                atol=1e-4,
            )


def test_trs_matrices_translate_rotate_then_scale():
    quarter_turn_about_z = [0, 0, np.sqrt(0.5), np.sqrt(0.5)]

    [matrix] = trs_matrices(
        np.array([[1.0, 2, 3]]),
        np.array([quarter_turn_about_z]),
        np.array([[2.0, 1, 1]]),
    )

    np.testing.assert_allclose(matrix @ [1, 0, 0, 1], [1, 4, 3, 1], atol=1e-9)
