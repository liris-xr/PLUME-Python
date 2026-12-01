import pandas as pd
import pytest

import plume
from plume.sample.common.marker_pb2 import Marker
from plume.sample.lsl.lsl_stream_pb2 import StreamOpen, StreamSample
from plume.sample.unity.identifiers_pb2 import ComponentIdentifier
from plume.sample.unity.xritk.xritk_interaction_pb2 import (
    XRITKInteraction,
    XRITKInteractionType,
)
from records import created, frame, game_object, write_record

S = 1_000_000_000
EEG_HEADER = """<?xml version="1.0"?>
<info><name>EEG</name><type>EEG</type><channel_count>2</channel_count>
<channel_format>float32</channel_format><nominal_srate>100</nominal_srate></info>
"""


def eeg_sample(*values):
    sample = StreamSample(stream_id="eeg")
    sample.float_values.value.extend(values)
    return sample


@pytest.fixture
def record(tmp_path):
    """Frames every 10 s from 10 to 50 s, markers, LSL and an interaction."""
    hand = ComponentIdentifier(guid="0" * 31 + "1", game_object=game_object(1))
    cup = ComponentIdentifier(guid="0" * 31 + "2", game_object=game_object(2))
    path = tmp_path / "record.plm"
    write_record(
        path,
        [
            [
                (frame(1, *created(1, None, "hand")), 10 * S),
                (StreamOpen(stream_id="eeg", xml_header=EEG_HEADER), 10 * S),
                (Marker(label="start"), 20 * S),
                (frame(2, *created(2, None, "cup")), 20 * S),
                (eeg_sample(1, 2), 25 * S),
                (
                    frame(
                        3,
                        XRITKInteraction(
                            interactor=hand,
                            interactable=cup,
                            type=XRITKInteractionType.XRITK_INTERACTION_TYPE_SELECT_ENTER,
                        ),
                    ),
                    30 * S,
                ),
                (eeg_sample(3, 4), 35 * S),
                (Marker(label="end"), 40 * S),
                (frame(4), 40 * S),
                (frame(5), 50 * S),
            ]
        ],
    )
    return plume.load(path)


def test_states_at_times_stay_as_they_were(record):
    first = record.at(15)
    later = record.at(45)

    assert [g.name for g in first.game_objects] == ["hand"]
    assert sorted(g.name for g in later.game_objects) == ["cup", "hand"]
    assert record.at(frame=2).time == 20


def test_markers_give_times_and_time_windows(record):
    task = record.between("start", "end")

    assert [f.time for f in task.frames()] == [20, 30, 40]
    assert list(task.markers().label) == ["start", "end"]
    assert task.duration == 20
    assert record.at("end").time == 40
    with pytest.raises(ValueError, match="start"):
        record.at("missing")


def test_lsl_streams_and_signals(record):
    [stream] = record.streams().itertuples()
    signal = record.signal("EEG")

    assert (stream.name, stream.channel_count, stream.nominal_srate) == (
        "EEG",
        2,
        100.0,
    )
    assert list(signal.index) == [25, 35]
    assert signal.values.tolist() == [[1, 2], [3, 4]]
    assert record.between(30).signal("eeg").values.tolist() == [[3, 4]]


def test_interactions(record):
    [interaction] = record.interactions().itertuples()

    assert (interaction.time, interaction.type) == (30, "select_enter")


def test_csv_export(record, tmp_path):
    folder = tmp_path / "csv"

    record.export_csv(folder)

    assert sorted(p.name for p in folder.iterdir()) == [
        "events.csv",
        "inputs.csv",
        "interactions.csv",
        "markers.csv",
        "objects.csv",
        "stream_0.csv",
        "streams.csv",
        "trajectories.csv",
    ]
    objects = pd.read_csv(folder / "objects.csv")
    trajectories = pd.read_csv(folder / "trajectories.csv")
    signal = pd.read_csv(folder / "stream_0.csv", index_col="time")
    assert list(objects.name) == ["hand", "cup"]
    # Static objects: one row at their creation.
    assert list(trajectories.time) == [10, 20]
    assert list(pd.read_csv(folder / "markers.csv").label) == ["start", "end"]
    assert signal.values.tolist() == [[1, 2], [3, 4]]


def test_load_reads_the_game_objects(record):
    assert "tracks" in vars(record._file)
