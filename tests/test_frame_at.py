import bisect
import random

import pytest

from plume.decoder.record_reader import RecordReader
from test_decode_equivalence import dump_frame

PATH = "tests/data/record.plm"


def full_read_dumps(indices):
    """The time and frame number of every frame, and the dumps of the
    states after the frames of the given indices."""
    times, numbers, dumps = [], [], {}
    with RecordReader(PATH) as reader:
        for i, frame in enumerate(reader.frames):
            times.append(frame.time_ns)
            numbers.append(frame.frame_number)
            if i in indices:
                dumps[i] = repr(dump_frame(frame))
    return times, numbers, dumps


@pytest.fixture(scope="module")
def frame_times():
    with RecordReader(PATH) as reader:
        return [f.time_ns for f in reader.frames]


def test_frame_at_gives_the_state_of_a_full_read(frame_times):
    first, last = frame_times[0], frame_times[-1]
    targets = random.Random(0).sample(range(first, last + 1), 20)
    # Backward, forward and repeated.
    targets += [first, last, targets[0], targets[0]]
    indices = [bisect.bisect_right(frame_times, t) - 1 for t in targets]
    _, _, dumps = full_read_dumps(set(indices))

    with RecordReader(PATH) as reader:
        for target, index in zip(targets, indices):
            state = reader.frame_at(time_ns=target)
            assert repr(dump_frame(state)) == dumps[index]


def test_frame_at_frame_number(frame_times):
    index = len(frame_times) // 2
    _, numbers, dumps = full_read_dumps({index})

    with RecordReader(PATH) as reader:
        state = reader.frame_at(frame_number=numbers[index])
        assert repr(dump_frame(state)) == dumps[index]


def test_frame_at_needs_one_target_from_the_first_frame(frame_times):
    with RecordReader(PATH) as reader:
        with pytest.raises(ValueError):
            reader.frame_at()
        with pytest.raises(ValueError):
            reader.frame_at(time_ns=frame_times[0] - 1)
