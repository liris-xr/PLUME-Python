from uuid import UUID

from plume.decoder.declarations import NULL_GUID, Declarations
from plume.sample.unity.identifiers_pb2 import (
    AssetDeclaration,
    AssetIdentifier,
    ComponentDeclaration,
    ComponentIdentifier,
    GameObjectDeclaration,
    GameObjectIdentifier,
    SceneIdentifier,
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
