"""Conversion of recorded values to plain Python values."""

from __future__ import annotations

import functools
import os
from typing import Any, Dict

from google.protobuf.descriptor import EnumDescriptor, FieldDescriptor
from google.protobuf.message import Message

from plume.decoder.declarations import Declarations

IDENTIFIERS = (
    "AssetIdentifier",
    "ComponentIdentifier",
    "GameObjectIdentifier",
    "SceneIdentifier",
)


def enum_name(descriptor: EnumDescriptor, value: int) -> str:
    """Returns the name of a recorded enum value without the prefix of its
    enum, in lower case: "performed" for INPUT_ACTION_PHASE_PERFORMED.

    An unknown value gives its number as a string.
    """
    value_descriptor = descriptor.values_by_number.get(value)
    if value_descriptor is None:
        return str(value)
    return value_descriptor.name[len(_prefix(descriptor)) :].lower()


@functools.cache
def _prefix(descriptor: EnumDescriptor) -> str:
    names = [value.name for value in descriptor.values]
    common = os.path.commonprefix(names) if len(names) > 1 else ""
    return common[: common.rfind("_") + 1]


def flatten(
    message: Message, declarations: Declarations, prefix: str = ""
) -> Dict[str, Any]:
    """Returns the fields of a message as Python values, by name.

    The fields of nested messages are given as "field.subfield", identifiers
    as the UUID of what they identify (resolved by the declarations), enums
    by name, repeated fields as lists and unset optional fields as None.
    """
    values = {}
    for field in message.DESCRIPTOR.fields:
        name = prefix + field.name
        value = getattr(message, field.name)
        if field.label == FieldDescriptor.LABEL_REPEATED:
            values[name] = [
                _value(field, item, declarations) for item in value
            ]
        elif field.has_presence and not message.HasField(field.name):
            if field.message_type is None:
                values[name] = None
        elif _is_nested(field):
            values.update(flatten(value, declarations, name + "."))
        else:
            values[name] = _value(field, value, declarations)
    return values


def _is_nested(field: FieldDescriptor) -> bool:
    return (
        field.message_type is not None
        and field.message_type.name not in IDENTIFIERS
    )


def _value(
    field: FieldDescriptor, value: Any, declarations: Declarations
) -> Any:
    if field.enum_type is not None:
        return enum_name(field.enum_type, value)
    if field.message_type is None:
        return value
    if field.message_type.name in IDENTIFIERS:
        return declarations.guid(value)
    return flatten(value, declarations)
