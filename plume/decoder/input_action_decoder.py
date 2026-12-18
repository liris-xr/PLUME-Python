"""Decoding of the input actions of a record."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any
from warnings import warn

from plume.decoder.raw_value_decoder import RawValueDecoder
from plume.decoder.sample_stream_reader import SampleStreamReader
from plume.decoder.values import enum_name
from plume.proxy.common.quaternion import Quaternion
from plume.proxy.common.vector2 import Vector2
from plume.proxy.common.vector3 import Vector3
from plume.sample.common.quaternion_pb2 import Quaternion as QuaternionSample
from plume.sample.common.vector2_pb2 import Vector2 as Vector2Sample
from plume.sample.common.vector3_pb2 import Vector3 as Vector3Sample
from plume.sample.unity.input_action_pb2 import (
    InputAction,
    InputActionDescription,
    InputActionPhase,
    InputActionType,
    RawValue,
    RawValueLayout,
)


def read_input_actions(reader: SampleStreamReader) -> Iterator[dict[str, Any]]:
    """Reads the input actions as rows, decoding their raw values with the
    layouts recorded before them.

    An action is described once, by the declaration its samples refer to by
    id; samples of records written before descriptions hold their action's
    name, binding paths and type themselves, as their raw values their type.
    """
    descriptions: dict[int, InputActionDescription] = {}
    # By layout id, and by type for the values of older records.
    raw_value_decoders: dict[int | str, RawValueDecoder] = {}
    for time_ns, sample in reader.samples(
        InputAction, InputActionDescription, RawValueLayout
    ):
        if isinstance(sample, InputActionDescription):
            descriptions[sample.id] = sample
            continue
        if isinstance(sample, RawValueLayout):
            decoder = RawValueDecoder(sample)
            raw_value_decoders[sample.type] = decoder
            if sample.id:
                raw_value_decoders[sample.id] = decoder
            continue

        description = descriptions.get(sample.action, sample)
        yield {
            "time_ns": time_ns,
            "action": description.name,
            "type": enum_name(InputActionType.DESCRIPTOR, description.type),
            "phase": enum_name(InputActionPhase.DESCRIPTOR, sample.phase),
            "value": _decode_value(sample, raw_value_decoders),
            "press_point": (
                sample.press_point if sample.HasField("press_point") else None
            ),
            "device_update_age_ns": sample.device_update_age,
            "binding_paths": list(description.binding_paths),
        }


def _decode_value(
    sample: InputAction,
    raw_value_decoders: dict[int | str, RawValueDecoder],
):
    field = sample.WhichOneof("value")
    value = None if field is None else getattr(sample, field)

    if isinstance(value, Vector2Sample):
        return Vector2(value.x, value.y)
    if isinstance(value, Vector3Sample):
        return Vector3(value.x, value.y, value.z)
    if isinstance(value, QuaternionSample):
        return Quaternion(value.x, value.y, value.z, value.w)
    if isinstance(value, RawValue):
        layout = value.layout or value.type
        decoder = raw_value_decoders.get(layout)
        # The layout precedes the values in the record, unless lost on write.
        if decoder is None:
            warn(f"No layout recorded for {layout}, value skipped.")
            return None
        return decoder.decode(value.data)
    return value
