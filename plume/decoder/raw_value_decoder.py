"""Decoding of raw values with the layouts recorded for their types."""

from __future__ import annotations

import enum
from typing import Any

import numpy as np

from plume.sample.unity.input_action_pb2 import (
    RawValueField,
    RawValueLayout,
    ScalarType,
)

_SCALAR_DTYPES = {
    ScalarType.SCALAR_TYPE_BOOL: np.dtype("?"),
    ScalarType.SCALAR_TYPE_INT8: np.dtype("i1"),
    ScalarType.SCALAR_TYPE_UINT8: np.dtype("u1"),
    ScalarType.SCALAR_TYPE_INT16: np.dtype("<i2"),
    ScalarType.SCALAR_TYPE_UINT16: np.dtype("<u2"),
    ScalarType.SCALAR_TYPE_INT32: np.dtype("<i4"),
    ScalarType.SCALAR_TYPE_UINT32: np.dtype("<u4"),
    ScalarType.SCALAR_TYPE_INT64: np.dtype("<i8"),
    ScalarType.SCALAR_TYPE_UINT64: np.dtype("<u8"),
    ScalarType.SCALAR_TYPE_FLOAT32: np.dtype("<f4"),
    ScalarType.SCALAR_TYPE_FLOAT64: np.dtype("<f8"),
    ScalarType.SCALAR_TYPE_CHAR16: np.dtype("<u2"),
}


class RawValueDecoder:
    """Decodes the raw values of one type, without knowing the type.

    Each value becomes a dict from field name (nested fields dotted, e.g.
    "position.x") to a Python scalar, an enum member for enum fields, or a
    numpy array for fixed-size buffers.
    """

    def __init__(self, layout: RawValueLayout):
        self.type_name = layout.type
        self.dtype = np.dtype(
            {
                "names": [field.name for field in layout.fields],
                "formats": [
                    (_SCALAR_DTYPES[field.type], (field.count,))
                    if field.count > 1
                    else _SCALAR_DTYPES[field.type]
                    for field in layout.fields
                ],
                "offsets": [field.offset for field in layout.fields],
                "itemsize": layout.size,
            }
        )
        self._enums = {
            field.name: _make_enum(field)
            for field in layout.fields
            if field.HasField("enumeration")
        }

    def decode(self, data: bytes) -> dict[str, Any]:
        """Returns the fields of a value from its bytes.

        Raises:
            ValueError: The data is not the size of the type.
        """
        if len(data) != self.dtype.itemsize:
            raise ValueError(
                f"{self.type_name} values are {self.dtype.itemsize} bytes,"
                f" got {len(data)}."
            )
        record = np.frombuffer(data, self.dtype)[0]
        return {
            name: self._decode_field(name, record[name])
            for name in self.dtype.names
        }

    def _decode_field(self, name: str, value: np.generic) -> Any:
        if isinstance(value, np.ndarray):
            return value.copy()
        enum_type = self._enums.get(name)
        if enum_type is None:
            return value.item()
        try:
            return enum_type(int(value))
        except ValueError:
            return int(value)


def _make_enum(field: RawValueField) -> type[enum.Enum]:
    dtype = _SCALAR_DTYPES[field.type]
    # Members are recorded as int64: wrap them into the field's range.
    width = 1 << (8 * dtype.itemsize) if dtype.kind == "u" else None
    members = [
        (member.name, member.value % width if width else member.value)
        for member in field.enumeration.members
    ]
    base = enum.IntFlag if field.enumeration.flags else enum.IntEnum
    return base(field.name, members)
