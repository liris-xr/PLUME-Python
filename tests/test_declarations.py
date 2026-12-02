from uuid import UUID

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
from records import frame, game_object, guid, write_record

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
