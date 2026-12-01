"""Conversion of recorded values to plain Python values."""

from __future__ import annotations

import functools
import os

from google.protobuf.descriptor import EnumDescriptor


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
