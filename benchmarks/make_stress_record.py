"""Writes a synthetic record of a large scene, to benchmark the decoding.

5000 game objects in a hierarchy, a tenth of them with a light and a fifth
with a renderer, 300 transforms and 20 lights updated per frame, 10 objects
created and 10 destroyed per frame, and a keyframe every 500 frames.

Usage: pixi run stress-record OUT.plm
"""

import argparse
import pathlib
import random
import sys

# The record builder of the tests writes records as the recorder does.
sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "tests"))

from records import (  # noqa: E402
    created,
    frame,
    game_object,
    transform,
    write_record,
)

from plume.sample.common.quaternion_pb2 import Quaternion  # noqa: E402
from plume.sample.common.vector3_pb2 import Vector3  # noqa: E402
from plume.sample.unity.game_object_pb2 import GameObjectDestroy  # noqa: E402
from plume.sample.unity.identifiers_pb2 import (  # noqa: E402
    ComponentIdentifier,
    SceneIdentifier,
)
from plume.sample.unity.light_pb2 import LightCreate, LightUpdate  # noqa: E402
from plume.sample.unity.mesh_renderer_pb2 import (
    MeshRendererCreate,  # noqa: E402
)
from plume.sample.unity.renderer_pb2 import RendererUpdate  # noqa: E402
from plume.sample.unity.scene_pb2 import LoadScene  # noqa: E402
from plume.sample.unity.transform_pb2 import TransformUpdate  # noqa: E402

N_OBJECTS = 5000
N_FRAMES = 2000
KEYFRAME_INTERVAL = 500
FRAME_NS = 11_111_111
SCENE = SceneIdentifier(
    guid="00000000-0000-0000-0000-0000000000aa", name="Stress", runtime_id=1
)


def component(index):
    return ComponentIdentifier(
        guid=f"00000000-0000-0000-0002-{index:012x}",
        game_object=game_object(index),
    )


def object_state(index, rng):
    """The creation and full state of a game object and its components."""
    parent = index % N_OBJECTS // 4
    samples = created(index, SCENE, f"object {index}")
    samples.append(
        TransformUpdate(
            component=transform(index),
            parent_transform=transform(parent) if parent else None,
            local_position=Vector3(x=rng.random(), y=rng.random()),
            local_rotation=Quaternion(w=1),
            local_scale=Vector3(x=1, y=1, z=1),
        )
    )
    if index % 10 == 0:
        samples.append(LightCreate(component=component(index)))
        samples.append(LightUpdate(component=component(index), intensity=1))
    elif index % 5 == 0:
        samples.append(MeshRendererCreate(component=component(index)))
        samples.append(
            RendererUpdate(component=component(index), enabled=True)
        )
    return samples


def frames(rng):
    # Index 0 would give the null guid.
    alive = list(range(1, N_OBJECTS + 1))
    next_index = N_OBJECTS + 1
    for number in range(N_FRAMES):
        if number % KEYFRAME_INTERVAL == 0:
            data = [LoadScene(scene=SCENE)]
            for index in alive:
                data += object_state(index, rng)
            yield frame(number, *data, keyframe=True)
            continue

        data = [
            TransformUpdate(
                component=transform(index),
                local_position=Vector3(x=rng.random(), y=rng.random()),
            )
            for index in rng.sample(alive, 300)
        ]
        data += [
            LightUpdate(component=component(index), intensity=rng.random())
            for index in rng.sample(alive[9:N_OBJECTS:10], 20)
        ]
        # Churn among leaves only, so that no parent is destroyed.
        for _ in range(10):
            data += object_state(next_index, rng)
            alive.append(next_index)
            next_index += 1
        for index in rng.sample(alive[N_OBJECTS:], 10):
            data.append(GameObjectDestroy(id=game_object(index)))
            alive.remove(index)
        yield frame(number, *data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    args = parser.parse_args()

    segments = []
    for number, sample in enumerate(frames(random.Random(0))):
        if number % KEYFRAME_INTERVAL == 0:
            segments.append([])
        segments[-1].append((sample, number * FRAME_NS))
    write_record(args.path, segments)


if __name__ == "__main__":
    main()
