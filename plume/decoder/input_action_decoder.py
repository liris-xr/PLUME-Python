from plume.sample.unity.input_action_pb2 import (
    InputAction as InputActionSample,
    RawValue as RawValueSample,
    RawValueLayout as RawValueLayoutSample,
)
from plume.sample.common.vector2_pb2 import Vector2 as Vector2Sample
from plume.sample.common.vector3_pb2 import Vector3 as Vector3Sample
from plume.sample.common.quaternion_pb2 import Quaternion as QuaternionSample

from plume.decoder.raw_value_decoder import RawValueDecoder
from plume.decoder.sample_stream_reader import SampleStreamReader
from plume.proxy.unity.input_action import (
    InputAction,
    InputActionType,
    InputActionPhase,
)
from plume.proxy.common.vector2 import Vector2
from plume.proxy.common.vector3 import Vector3
from plume.proxy.common.quaternion import Quaternion

from typing import Dict, Iterator
from warnings import warn


class InputActionDecoder(Iterator[InputAction]):
    _stream_reader: SampleStreamReader
    _raw_value_decoders: Dict[str, RawValueDecoder]

    def __init__(self, filepath: str):
        self._stream_reader = SampleStreamReader.open(filepath)
        self._raw_value_decoders = {}

    def close(self):
        self._stream_reader.close()

    def __next__(self) -> InputAction:
        while True:
            sample, time_ns = self._stream_reader.parse_next(
                [InputActionSample, RawValueLayoutSample]
            )
            if not isinstance(sample, RawValueLayoutSample):
                break
            self._raw_value_decoders[sample.type] = RawValueDecoder(sample)

        if sample is None:
            raise StopIteration

        input_action_type = InputActionType.from_message(sample.type)
        binding_paths = sample.binding_paths
        value_field = sample.WhichOneof("value")

        if value_field is None:
            value = None
        else:
            value = getattr(sample, value_field)

            if isinstance(value, Vector2Sample):
                value = Vector2(value.x, value.y)
            elif isinstance(value, Vector3Sample):
                value = Vector3(value.x, value.y, value.z)
            elif isinstance(value, QuaternionSample):
                value = Quaternion(value.x, value.y, value.z, value.w)
            elif isinstance(value, RawValueSample):
                value = self._decode_raw_value(value)

        return InputAction(
            time_ns=time_ns,
            name=sample.name,
            binding_paths=binding_paths,
            type=input_action_type,
            phase=InputActionPhase(sample.phase),
            value=value,
            press_point=(
                sample.press_point if sample.HasField("press_point") else None
            ),
        )

    def _decode_raw_value(self, raw: RawValueSample):
        decoder = self._raw_value_decoders.get(raw.type)
        # The layout precedes the values in the record, unless lost on write.
        if decoder is None:
            warn(f"No layout recorded for {raw.type}, value skipped.")
            return None
        return decoder.decode(raw.data)
