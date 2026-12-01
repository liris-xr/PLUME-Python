from __future__ import annotations

from typing import Any, Tuple, Union, TYPE_CHECKING
from uuid import UUID
from abc import ABC

from plume.proxy.state import HasState

if TYPE_CHECKING:
    from plume.proxy.unity.game_object import GameObject


class Component(HasState, ABC):
    """A component, whose recorded fields are also readable as attributes.

    An attribute that the proxy does not define is read from the most recently
    updated state that declares it: None if it was never recorded.
    """

    _guid: UUID
    _game_object: GameObject
    _type_names: list[str]

    def __init__(self, guid: Union[str, UUID], game_object: GameObject):
        self._guid = UUID(guid) if isinstance(guid, str) else guid
        self._game_object = game_object
        self._states = {}
        self._type_names = []

    @property
    def guid(self) -> UUID:
        return self._guid

    @property
    def game_object(self) -> GameObject:
        return self._game_object

    @property
    def type_name(self) -> str:
        """The recorded type, e.g. "Light"."""
        return self.type_names[0]

    @property
    def type_names(self) -> Tuple[str, ...]:
        """Every recorded type, e.g. ("Selectable", "Toggle") for a toggle."""
        return tuple(self._type_names) or (type(self).__name__,)

    def __getattr__(self, name: str) -> Any:
        # Private names are not fields: copy and pickle probe them.
        if name.startswith("_"):
            raise AttributeError(name)

        declared = False
        for key, message in reversed(self._states.items()):
            field = message.DESCRIPTOR.fields_by_name.get(name)
            # States kept per item are only read through state().
            if field is None or isinstance(key, tuple):
                continue
            if not field.has_presence or message.HasField(name):
                return getattr(message, name)
            declared = True

        if declared:
            return None
        raise AttributeError(
            f"{type(self).__name__} has no attribute {name!r}"
        )

    def __hash__(self) -> int:
        return hash(self.guid)

    def __str__(self) -> str:
        return f"{self.type_name} (guid={self.guid})"

    def __repr__(self) -> str:
        return f"{self.type_name}(guid={self.guid})"
