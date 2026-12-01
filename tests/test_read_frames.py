import pytest
import plume


def test_load():
    reader = plume.RecordReader("tests/data/record.plm")

    try:
        for frame in reader.frames:
            pass
    except Exception as e:
        pytest.fail("Failed to read frames: " + str(e))


def _positions(frame):
    return {
        go.guid: (go.active, tuple(go.transform._local_position.numpy()))
        for go in frame.game_objects
    }


def test_seeking_from_each_keyframe_gives_the_state_of_a_full_read():
    from plume.decoder.record_metadata_decoder import decode_record_metrics

    path = "tests/data/record.plm"
    keyframes = decode_record_metrics(path).keyframes
    assert len(keyframes) > 1

    with plume.RecordReader(path) as reader:
        full = {f.time_ns: _positions(f) for f in reader.frames}
        for keyframe in keyframes[1:]:
            for frame in reader.frames_from(start_ns=keyframe.timestamp):
                assert _positions(frame) == full[frame.time_ns]
