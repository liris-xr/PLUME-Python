from uuid import UUID

import pytest

import plume
from plume.sample.common.color_pb2 import Color
from plume.sample.unity.identifiers_pb2 import (
    AssetIdentifier,
    ComponentIdentifier,
)
from plume.sample.unity.game_object_pb2 import GameObjectDestroy
from plume.sample.unity.light_pb2 import (
    LightCreate,
    LightDestroy,
    LightType,
    LightUpdate,
)
from plume.sample.unity.material_pb2 import MaterialUpdate
from plume.sample.unity.time_pb2 import TimeUpdate
from plume.sample.unity.ui.button_pb2 import ButtonClick
from records import created, frame, game_object, write_record

S = 1_000_000_000
LIGHT = ComponentIdentifier(
    guid="00000000-0000-0000-0002-000000000001", game_object=game_object(1)
)
BUTTON = ComponentIdentifier(
    guid="00000000-0000-0000-0002-000000000002", game_object=game_object(2)
)
MATERIAL = AssetIdentifier(guid="00000000-0000-0000-0003-000000000001")


@pytest.fixture
def record(tmp_path):
    """A red spot light at intensity 1, then 2 at 2 s, recorded again by the
    keyframe at 3 s; a button clicked at 2 s."""
    path = tmp_path / "record.plm"
    write_record(
        path,
        [
            [
                (
                    frame(
                        1,
                        *created(1, None, "Lamp"),
                        *created(2, None, "Button"),
                        LightCreate(component=LIGHT),
                        LightUpdate(
                            component=LIGHT,
                            type=LightType.LIGHT_TYPE_SPOT,
                            intensity=1,
                            color=Color(r=1, a=1),
                        ),
                        TimeUpdate(time_scale=1),
                        MaterialUpdate(material=MATERIAL, render_queue=2000),
                    ),
                    1 * S,
                ),
                (
                    frame(
                        2,
                        LightUpdate(component=LIGHT, intensity=2),
                        ButtonClick(component=BUTTON),
                    ),
                    2 * S,
                ),
            ],
            [
                (
                    frame(
                        3,
                        LightUpdate(
                            component=LIGHT,
                            type=LightType.LIGHT_TYPE_SPOT,
                            intensity=2,
                            color=Color(r=1, a=1),
                        ),
                        keyframe=True,
                    ),
                    3 * S,
                ),
            ],
        ],
    )
    return plume.load(path)


def test_states_are_the_full_states_after_each_change(record):
    lights = record.states("Light")

    assert list(lights.time) == [1, 2]
    assert list(lights.intensity) == [1, 2]
    assert list(lights["color.r"]) == [1, 1]
    assert list(lights.type) == ["spot", "spot"]
    assert set(lights.object) == {"Lamp"}
    assert set(lights.guid) == {UUID(game_object(1).guid)}
    assert set(lights.component) == {UUID(LIGHT.guid)}


def test_states_in_a_window_start_with_the_states_before(record):
    lights = record.between(2.5).states("Light")

    assert list(lights.time) == [2.5]
    assert list(lights.intensity) == [2]


def test_states_in_a_window_skip_the_destroyed_objects(tmp_path):
    path = tmp_path / "record.plm"
    light = ComponentIdentifier(
        guid="00000000-0000-0000-0002-000000000003", game_object=game_object(3)
    )
    write_record(
        path,
        [
            [
                (
                    frame(
                        1,
                        *created(3, None, "Old"),
                        LightUpdate(component=light, intensity=1),
                    ),
                    1 * S,
                ),
                (frame(2, GameObjectDestroy(id=game_object(3))), 2 * S),
                (frame(3), 3 * S),
            ]
        ],
    )

    assert plume.load(path).between(2.5).states("Light").empty


def test_states_of_objects(record):
    assert len(record.states("Light", objects="Lamp")) == 2
    assert len(record.states("Light", objects="Button")) == 0


def test_states_of_assets_and_scenes(record):
    materials = record.states("Material")
    times = record.states("Time")

    assert list(materials.guid) == [UUID(MATERIAL.guid)]
    assert list(materials.render_queue) == [2000]
    assert list(times.columns) == [
        "time",
        "delta_times",
        "unscaled_delta_times",
        "time_scale",
    ]


def test_unknown_types_name_the_known_ones(record):
    with pytest.raises(ValueError, match="'Light'"):
        record.states("Lights")
    with pytest.raises(ValueError, match="'ButtonClick'"):
        record.events("Click")


def test_events(record):
    events = record.events()

    assert events.to_dict("records") == [
        {
            "time": 2,
            "type": "ButtonClick",
            "object": "Button",
            "guid": UUID(game_object(2).guid),
            "component": UUID(BUTTON.guid),
        }
    ]
    assert record.events("ButtonClick").equals(events)
    assert record.between(3).events().empty


def test_states_in_a_window_skip_the_destroyed_components(tmp_path):
    path = tmp_path / "record.plm"
    write_record(
        path,
        [
            [
                (
                    frame(
                        1,
                        *created(1, None, "Lamp"),
                        LightUpdate(component=LIGHT, intensity=1),
                    ),
                    1 * S,
                ),
                (frame(2, LightDestroy(component=LIGHT)), 2 * S),
                (frame(3, LightUpdate(component=LIGHT, range=4)), 3 * S),
            ]
        ],
    )
    record = plume.load(path)

    assert record.between(2.5, 2.9).states("Light").empty
    # A component created again starts from an empty state.
    assert record.states("Light").intensity.isna().tolist() == [False, True]
