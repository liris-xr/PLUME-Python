"""Resolution of the ids that the samples refer to objects by."""

from __future__ import annotations

from typing import Optional, Union, get_args
from uuid import UUID

from plume.proxy.collection import to_uuid
from plume.sample.unity.identifiers_pb2 import (
    AssetDeclaration,
    AssetIdentifier,
    ComponentDeclaration,
    ComponentIdentifier,
    GameObjectDeclaration,
    GameObjectIdentifier,
    SceneIdentifier,
)

Declaration = Union[
    GameObjectDeclaration, ComponentDeclaration, AssetDeclaration
]
Identifier = Union[
    GameObjectIdentifier, ComponentIdentifier, AssetIdentifier, SceneIdentifier
]

# The names of the identifier types, as in the descriptors of the samples.
IDENTIFIER_NAMES = frozenset(t.DESCRIPTOR.name for t in get_args(Identifier))

NULL_GUID = UUID(int=0)

# Ids are numbered per kind: the identifier type of each declaration type.
IDENTIFIER_TYPES = {
    GameObjectDeclaration: GameObjectIdentifier,
    ComponentDeclaration: ComponentIdentifier,
    AssetDeclaration: AssetIdentifier,
}


class Declarations:
    """The game objects, components and assets declared so far in a record,
    by id."""

    def __init__(self):
        self._declarations: dict[tuple[type, int], Declaration] = {}

    def add(self, declaration: Declaration):
        identifier_type = IDENTIFIER_TYPES[type(declaration)]
        self._declarations[identifier_type, declaration.id] = declaration

    def get(self, identifier: Identifier) -> Optional[Declaration]:
        """Returns the declaration of an id, or None for id 0 (none) and an
        undeclared id."""
        return self._declarations.get((type(identifier), identifier.id))

    def guid(self, identifier: Identifier) -> Optional[UUID]:
        """Returns the guid of what an identifier identifies: the null guid for
        id 0 (none), as Unity gives it, or None if the id is undeclared."""
        if isinstance(identifier, SceneIdentifier):
            return to_uuid(identifier.guid)
        if identifier.id == 0:
            return NULL_GUID
        declaration = self.get(identifier)
        return None if declaration is None else to_uuid(declaration.guid)
