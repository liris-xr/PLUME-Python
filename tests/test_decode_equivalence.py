"""Checks that the decoded states stay the same, e.g. when optimizing."""

import hashlib
import json
import pathlib

from plume.decoder.record_reader import RecordReader

DIGESTS_PATH = pathlib.Path(__file__).parent / "data" / "frame_digests.json"
# Dumping every frame would make the test slow.
DUMPED_FRAME_INTERVAL = 25


def _states(proxy):
    return sorted(
        (repr(key), message.SerializeToString(deterministic=True))
        for key, message in proxy.states.items()
    )


def _guid(proxy):
    return None if proxy is None else str(proxy.guid)


def dump_frame(frame):
    """A canonical description of the state of the frame."""
    game_objects = []
    for game_object in frame.game_objects:
        transform = game_object.transform
        components = sorted(
            (str(c.guid), c.type_names, repr(c), _states(c))
            for c in game_object.components
        )
        game_objects.append(
            (
                str(game_object.guid),
                game_object.name,
                game_object.active,
                game_object.tag,
                game_object.layer,
                game_object.scene and game_object.scene.runtime_id,
                _guid(transform.parent),
                transform.sibling_index,
                components,
            )
        )
    return (
        frame.frame_number,
        frame.time_ns,
        sorted((s.runtime_id, s.name) for s in frame.scenes),
        frame.active_scene and frame.active_scene.runtime_id,
        sorted(game_objects),
        sorted((str(a.guid), _states(a)) for a in frame.assets),
        _states(frame),
        [(_guid(e.component), e.data.SerializeToString()) for e in frame.events],
    )


def states_digest(path):
    """A digest of the states after regularly spaced frames of the record."""
    digest = hashlib.sha1()
    with RecordReader(path) as reader:
        for i, frame in enumerate(reader.frames):
            if i % DUMPED_FRAME_INTERVAL == 0:
                digest.update(repr(dump_frame(frame)).encode())
    return digest.hexdigest()


def test_decoding_gives_the_same_states():
    for path, digest in json.loads(DIGESTS_PATH.read_text()).items():
        assert states_digest(path) == digest, path
