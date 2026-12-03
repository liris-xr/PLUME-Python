import pytest

from plume.decoder.frame.decoders import TYPED_DECODERS
from plume.decoder.frame.generic import (
    Kind,
    classify,
    merge,
    state_key,
    type_name_of,
)
from plume.decoder.sample_stream_reader import all_message_types
from plume.sample.common.vector3_pb2 import Vector3
from plume.sample.unity.animator_pb2 import (
    AnimatorLayerState,
    AnimatorParameter,
    AnimatorUpdate,
)
from plume.sample.unity.collider_pb2 import BoxColliderUpdate
from plume.sample.unity.identifiers_pb2 import AssetIdentifier
from plume.sample.unity.line_renderer_pb2 import LineRendererPositionsUpdate
from plume.sample.unity.material_pb2 import (
    MaterialProperty,
    MaterialUpdate,
    RendererPropertyBlockUpdate,
)
from plume.sample.unity.mesh_pb2 import MeshUpdate
from plume.sample.unity.renderer_pb2 import RendererUpdate
from plume.sample.unity.ui.rect_transform_pb2 import RectTransformUpdate
from plume.sample.unity.urp.volume_pb2 import (
    VolumeComponentUpdate,
    VolumeParameter,
    VolumeUpdate,
)
from plume.sample.unity.visual_effect_pb2 import (
    VisualEffectProperty,
    VisualEffectUpdate,
)


def frame_sample_descriptors():
    """The messages that are neither part of another nor top-level samples."""
    descriptors = [t.DESCRIPTOR for t in all_message_types()]

    def with_nested_types(d):
        yield d
        for nested_type in d.nested_types:
            yield from with_nested_types(nested_type)

    field_types = {
        f.message_type.full_name
        for d in descriptors
        for t in with_nested_types(d)
        for f in t.fields
        if f.message_type is not None
    }
    return [d for d in descriptors if d.full_name not in field_types]


def names_of_kind(kind):
    return {
        d.name for d in frame_sample_descriptors() if classify(d) is kind
    }


def test_samples_identifying_game_objects_or_scenes_have_a_typed_decoder():
    for descriptor in frame_sample_descriptors():
        if classify(descriptor) is Kind.OTHER:
            assert descriptor._concrete_class in TYPED_DECODERS


def test_events_and_runtime_assets_are_classified():
    assert names_of_kind(Kind.COMPONENT_EVENT) == {
        "AnimationEventFired",
        "AudioSourceEvent",
        "ButtonClick",
        "InputFieldEndEdit",
        "ParticleSystemEvent",
        "VisualEffectEvent",
    }
    assert names_of_kind(Kind.ASSET_UPDATE) == {
        "MaterialUpdate",
        "MeshUpdate",
        "VolumeComponentUpdate",
    }
    assert "RenderSettingsUpdate" in names_of_kind(Kind.GLOBAL)


@pytest.mark.parametrize(
    "message, type_name",
    [(VolumeUpdate, "Volume"), (VisualEffectProperty, "VisualEffectProperty")],
)
def test_type_name_is_the_recorded_type(message, type_name):
    assert type_name_of(message.DESCRIPTOR) == type_name


def test_unset_fields_keep_their_value_and_set_ones_replace_it():
    state = VolumeUpdate(enabled=True, weight=0.5)

    merged = merge(state, VolumeUpdate(enabled=False))

    assert (merged.enabled, merged.weight) == (False, 0.5)
    assert state.enabled


def test_messages_are_replaced_even_by_zeros():
    state = RectTransformUpdate(local_position=Vector3(x=1, y=2, z=3))

    merged = merge(state, RectTransformUpdate(local_position=Vector3()))

    assert merged.local_position == Vector3()


def test_repeated_fields_are_replaced_even_by_an_empty_list():
    state = LineRendererPositionsUpdate(positions=[1, 2, 3])

    assert list(merge(state, LineRendererPositionsUpdate()).positions) == []


def test_wrapped_lists_are_replaced_not_appended():
    def renderer(*ids):
        update = RendererUpdate()
        update.materials.ids.extend(AssetIdentifier(id=i) for i in ids)
        return update

    merged = merge(renderer(1, 2), renderer(3))

    assert [i.id for i in merged.materials.ids] == [3]


def test_partial_messages_are_merged():
    state = BoxColliderUpdate()
    state.collider.enabled = True
    update = BoxColliderUpdate()
    update.collider.is_trigger = True

    merged = merge(state, update)

    assert merged.collider.enabled and merged.collider.is_trigger


def test_snapshots_replace_the_state():
    state = MeshUpdate(vertices=[1, 2, 3], normals=[0, 1, 0])

    merged = merge(state, MeshUpdate(vertices=[4, 5, 6]))

    assert list(merged.normals) == []


def test_a_partial_mesh_update_keeps_the_unchanged_data():
    state = MeshUpdate(vertices=[1, 2, 3], normals=[0, 1, 0], uvs=[{"channel": 0}])
    changes = MeshUpdate(
        vertices=[4, 5, 6],
        unchanged_fields=[
            MeshUpdate.NORMALS_FIELD_NUMBER,
            MeshUpdate.UVS_FIELD_NUMBER,
        ],
    )

    merged = merge(state, changes)

    assert list(merged.vertices) == [4, 5, 6]
    assert list(merged.normals) == [0, 1, 0]
    assert len(merged.uvs) == 1
    assert not merged.unchanged_fields


def test_animator_parameters_and_layers_are_merged_by_key():
    state = AnimatorUpdate(
        parameters=[
            AnimatorParameter(name="speed", float_value=1),
            AnimatorParameter(name="jump", bool_value=False),
        ],
        layers=[AnimatorLayerState(layer=0, clip="idle")],
    )
    update = AnimatorUpdate(
        parameters=[AnimatorParameter(name="jump", bool_value=True)],
        layers=[AnimatorLayerState(layer=1, clip="wave")],
    )

    merged = merge(state, update)

    assert {p.name: p.WhichOneof("value") for p in merged.parameters} == {
        "speed": "float_value",
        "jump": "bool_value",
    }
    assert [p.bool_value for p in merged.parameters if p.name == "jump"] == [
        True
    ]
    assert [layer.clip for layer in merged.layers] == ["idle", "wave"]


def test_a_new_animator_controller_resets_parameters_and_layers():
    state = AnimatorUpdate(
        parameters=[AnimatorParameter(name="speed", float_value=1)]
    )
    update = AnimatorUpdate(
        controller=AssetIdentifier(id=2),
        parameters=[AnimatorParameter(name="run", bool_value=True)],
    )

    assert [p.name for p in merge(state, update).parameters] == ["run"]


def test_material_textures_keep_their_value_and_scale_offset():
    state = MaterialUpdate(
        properties=[
            MaterialProperty(
                name="_MainTex", texture_value=AssetIdentifier(id=1)
            )
        ]
    )
    update = MaterialUpdate(properties=[MaterialProperty(name="_MainTex")])
    update.properties[0].texture_scale_offset_value.x = 2

    merged = merge(state, update)

    assert [p.WhichOneof("value") for p in merged.properties] == [
        "texture_value",
        "texture_scale_offset_value",
    ]


def test_material_keywords_are_enabled_and_disabled():
    state = MaterialUpdate(enabled_keywords=["A", "B"])
    update = MaterialUpdate(enabled_keywords=["C"], disabled_keywords=["A"])

    merged = merge(state, update)

    assert list(merged.enabled_keywords) == ["B", "C"]
    assert list(merged.disabled_keywords) == []


def test_visual_effect_properties_are_merged_by_name():
    state = VisualEffectUpdate(
        properties=[
            VisualEffectProperty(name="rate", float_value=1),
            VisualEffectProperty(name="size", float_value=2),
        ]
    )
    update = VisualEffectUpdate(
        properties=[VisualEffectProperty(name="rate", float_value=3)]
    )

    merged = merge(state, update)

    assert [(p.name, p.float_value) for p in merged.properties] == [
        ("rate", 3),
        ("size", 2),
    ]


def test_volume_component_parameters_are_merged_by_name():
    state = VolumeComponentUpdate(
        type="Bloom",
        parameters=[
            VolumeParameter(name="intensity", float_value=1),
            VolumeParameter(name="threshold", float_value=0.9),
        ],
    )
    update = VolumeComponentUpdate(
        type="Bloom",
        active=False,
        parameters=[VolumeParameter(name="intensity", float_value=2)],
    )

    merged = merge(state, update)

    assert [p.float_value for p in merged.parameters] == [2, pytest.approx(0.9)]
    assert not merged.active


def test_states_kept_per_item_are_keyed_by_item():
    block = RendererPropertyBlockUpdate(material_index=1)
    bloom = VolumeComponentUpdate(type="Bloom")

    assert state_key(block) == (RendererPropertyBlockUpdate, 1)
    assert state_key(bloom) == (VolumeComponentUpdate, "Bloom")
    assert state_key(VolumeUpdate()) is VolumeUpdate
