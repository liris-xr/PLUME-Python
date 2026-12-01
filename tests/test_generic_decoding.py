from copy import deepcopy
import warnings

import pytest

import plume
from plume.decoder.record_metadata_decoder import decode_record_metrics
from plume.proxy.unity.component import GenericComponent
from plume.sample.common.vector2_pb2 import Vector2
from plume.sample.record_pb2 import RecordMetadata
from plume.sample.unity.identifiers_pb2 import (
    AssetIdentifier,
    ComponentIdentifier,
)
from plume.sample.unity.light_pb2 import LightCreate, LightUpdate
from plume.sample.unity.material_pb2 import (
    MaterialCreate,
    MaterialDestroy,
    MaterialUpdate,
)
from plume.sample.unity.mesh_renderer_pb2 import MeshRendererCreate
from plume.sample.unity.renderer_pb2 import RendererUpdate
from plume.sample.unity.time_pb2 import TimeUpdate
from plume.sample.unity.ui.button_pb2 import ButtonClick
from plume.sample.unity.ui.rect_transform_pb2 import RectTransformUpdate
from plume.sample.unity.ui.selectable_pb2 import SelectableCreate
from plume.sample.unity.ui.toggle_pb2 import ToggleCreate, ToggleUpdate
from records import created, frame, game_object, transform, write_record


def component(index, game_object_index=1):
    return ComponentIdentifier(
        guid=f"00000000-0000-0000-0002-{index:012x}",
        game_object=game_object(game_object_index),
    )


def decode(tmp_path, *frames):
    """Returns a copy of the state after each frame."""
    path = tmp_path / "record.plm"
    write_record(path, [[(f, i) for i, f in enumerate(frames, start=1)]])
    reader = plume.load(str(path))
    return list([deepcopy(f) for f in reader.frames()])


def only_component(frame):
    [game_object] = frame.game_objects
    [component] = [
        c for c in game_object.components if c is not game_object.transform
    ]
    return component


def test_recorded_fields_are_read_as_attributes(tmp_path):
    [state] = decode(
        tmp_path,
        frame(
            1,
            *created(1, None, "light"),
            LightCreate(component=component(1)),
            LightUpdate(component=component(1), intensity=2),
        ),
    )

    light = only_component(state)
    assert isinstance(light, GenericComponent)
    assert light.type_name == "Light"
    assert light.intensity == 2
    assert light.range is None
    with pytest.raises(AttributeError):
        light.not_a_field


def test_a_component_recorded_under_several_types_has_them_all(tmp_path):
    [state] = decode(
        tmp_path,
        frame(
            1,
            *created(1, None, "toggle"),
            SelectableCreate(component=component(1)),
            ToggleCreate(component=component(1)),
            ToggleUpdate(component=component(1), is_on=True),
        ),
    )

    [game_object] = state.game_objects
    [toggle] = game_object.components.with_type_name("Selectable")
    assert toggle.type_names == ("Selectable", "Toggle")
    assert toggle is game_object.components.with_type_name("Toggle")[0]
    assert toggle.is_on


def test_keyframes_record_creations_again_without_resetting(tmp_path):
    states = decode(
        tmp_path,
        frame(
            1,
            *created(1, None, "light"),
            LightCreate(component=component(1)),
            LightUpdate(component=component(1), intensity=2, range=5),
        ),
        frame(
            2,
            *created(1, None, "light"),
            LightCreate(component=component(1)),
            LightUpdate(component=component(1), intensity=3),
            keyframe=True,
        ),
    )

    light = only_component(states[-1])
    assert (light.intensity, light.range, light.type_names) == (3, 5, ("Light",))


def test_typed_proxies_read_other_recorded_fields(tmp_path):
    [state] = decode(
        tmp_path,
        frame(
            1,
            *created(1, None, "cube"),
            MeshRendererCreate(component=component(1)),
            RendererUpdate(
                component=component(1), enabled=False, sorting_order=3
            ),
            RectTransformUpdate(
                component=transform(1), anchor_min=Vector2(x=0.5, y=0.5)
            ),
        ),
    )

    renderer = only_component(state)
    assert renderer.type_name == "MeshRenderer"
    assert (renderer.enabled, renderer.sorting_order) == (False, 3)
    [game_object] = state.game_objects
    assert game_object.transform.anchor_min == Vector2(x=0.5, y=0.5)


def test_events_are_listed_for_their_frame_only(tmp_path):
    states = decode(
        tmp_path,
        frame(
            1,
            *created(1, None, "button"),
            SelectableCreate(component=component(1)),
            ButtonClick(component=component(1)),
            ButtonClick(component=component(2)),
        ),
        frame(2),
    )

    [known, unknown] = states[0].events
    assert known.component is only_component(states[0])
    assert isinstance(known.data, ButtonClick)
    assert unknown.component is None
    assert states[1].events == []


def test_runtime_assets_and_global_samples_have_states(tmp_path):
    material = AssetIdentifier(guid="00000000-0000-0000-0003-000000000001")
    states = decode(
        tmp_path,
        frame(
            1,
            MaterialCreate(material=material),
            MaterialUpdate(material=material, render_queue=3000),
            TimeUpdate(time_scale=0.5),
        ),
        frame(2, MaterialDestroy(material=material)),
    )

    [asset] = states[0].assets
    assert asset.state(MaterialUpdate).render_queue == 3000
    assert states[0].state("TimeUpdate").time_scale == 0.5
    assert len(states[1].assets) == 0


def test_the_test_record_decodes_without_warnings():
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        reader = plume.load("tests/data/record.plm")
        for state in reader.frames():
            pass

    components = [c for g in state.game_objects for c in g.components]
    [light] = [c for c in components if c.type_name == "Light"]
    assert light.intensity > 0
    assert any("Toggle" in c.type_names for c in components)
    assert {"TimeUpdate", "RenderSettingsUpdate"} <= {
        key.DESCRIPTOR.name for key in state.states
    }


def test_timeless_samples_repeated_by_segments_are_read_once():
    reader = plume.load("tests/data/record.plm")
    assert len(decode_record_metrics(reader.path).keyframes) > 1
    assert [t for t, _ in reader.samples(RecordMetadata)] == [None]
