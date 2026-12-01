"""Latest states of the samples recorded for a proxy."""

from __future__ import annotations

from types import MappingProxyType
from typing import Hashable, Mapping, Optional, Type, Union

from google.protobuf.message import Message


class HasState:
    """Gives access to the states merged from the updates of a proxy.

    A state is keyed by its message type, or by (message type, key) for the
    updates of one item among several (e.g. a property block per material).
    """

    _states: dict[Hashable, Message]

    @property
    def states(self) -> Mapping[Hashable, Message]:
        return MappingProxyType(self._states)

    def state(
        self,
        message_type: Union[Type[Message], str],
        key: Optional[Hashable] = None,
    ) -> Optional[Message]:
        """Returns the state of the given message type, or None.

        Args:
            message_type: The message class, or its short or full name.
            key: The item key, for the states kept per item.
        """
        for state_key, message in self._states.items():
            state_type, item_key = (
                state_key
                if isinstance(state_key, tuple)
                else (state_key, None)
            )
            if item_key == key and message_type in (
                state_type,
                state_type.DESCRIPTOR.name,
                state_type.DESCRIPTOR.full_name,
            ):
                return message
        return None
