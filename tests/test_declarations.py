from uuid import UUID

import pytest

import plume
from plume.decoder.declarations import NULL_GUID, Declarations
from plume.record import Record
from plume.sample.unity.identifiers_pb2 import (
    AssetDeclaration,
    AssetIdentifier,
    ComponentDeclaration,
    ComponentIdentifier,
    GameObjectDeclaration,
    GameObjectIdentifier,
    SceneIdentifier,
)
from plume.sample.unity.game_object_pb2 import GameObjectCreate
from plume.sample.unity.light_pb2 import LightUpdate
from plume.sample.unity.transform_pb2 import TransformUpdate
from plume.sample.unity.ui.button_pb2 import ButtonClick
from records import (
    component,
    created,
    declarations,
    frame,
    game_object,
    guid,
    segment,
    transform,
    write_record,
)

GUID_1 = "00000000-0000-0000-0000-000000000001"
GUID_2 = "00000000-0000-0000-0000-000000000002"


def test_ids_are_resolved_per_kind():
    declarations = Declarations()
    declarations.add(GameObjectDeclaration(id=1, guid=GUID_1))
    declarations.add(
        ComponentDeclaration(
            id=1, guid=GUID_2, game_object=GameObjectIdentifier(id=1)
        )
    )

    assert declarations.guid(GameObjectIdentifier(id=1)) == UUID(GUID_1)
    assert declarations.guid(ComponentIdentifier(id=1)) == UUID(GUID_2)
    assert declarations.get(ComponentIdentifier(id=1)).game_object.id == 1
    assert declarations.get(AssetIdentifier(id=1)) is None


def test_none_and_undeclared_ids():
    declarations = Declarations()
    declarations.add(AssetDeclaration(id=1, guid=GUID_1))

    assert declarations.guid(AssetIdentifier()) == NULL_GUID
    assert declarations.guid(AssetIdentifier(id=2)) is None


def test_scenes_keep_their_guid():
    scene = SceneIdentifier(guid=GUID_1, runtime_id=7)

    assert Declarations().guid(scene) == UUID(GUID_1)


def test_a_record_resolves_the_ids_of_its_samples(tmp_path):
    path = tmp_path / "record.plm"
    write_record(
        path,
        [
            [(frame(0, GameObjectCreate(id=game_object(1)), keyframe=True), 0)],
            # Declared in the last segment only.
            [(frame(1, GameObjectCreate(id=game_object(2)), keyframe=True), 10)],
        ],
    )
    record = Record(str(path))

    assert record.guid(game_object(2)) == UUID(guid(game_object(2)))
    assert record.guid(GameObjectIdentifier()) == NULL_GUID
    assert record.guid(game_object(3)) is None


def test_samples_of_undeclared_ids_are_skipped(tmp_path):
    path = tmp_path / "record.plm"
    undeclared = component(1, game_object_index=2)
    path.write_bytes(
        segment(
            [
                (
                    frame(
                        1,
                        *created(1, None, "Lamp"),
                        *created(2, None, "Undeclared"),
                        TransformUpdate(
                            component=transform(1),
                            parent_transform=transform(2),
                        ),
                        TransformUpdate(component=transform(2)),
                        LightUpdate(component=undeclared, intensity=1),
                        ButtonClick(component=undeclared),
                    ),
                    1,
                )
            ],
            declared=declarations(game_object(1)),
        )
    )

    with pytest.warns(UserWarning, match="undeclared"):
        record = plume.load(path)
    with pytest.warns(UserWarning, match="undeclared"):
        assert record.states("Light").empty
    with pytest.warns(UserWarning, match="undeclared"):
        assert record.events().empty
    [lamp] = record.objects()
    assert lamp.path == "Lamp"
