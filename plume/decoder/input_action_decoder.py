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
    ButtonState,
)
from plume.proxy.common.vector2 import Vector2
from plume.proxy.common.vector3 import Vector3
from plume.proxy.common.quaternion import Quaternion

from typing import Dict, Iterator


class InputActionDecoder(Iterator[InputAction]):
    _stream_reader: SampleStreamReader
    # Raw value decoders by type name, from the layouts recorded before the
    # first value of each type.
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
                value = self._raw_value_decoders[value.type].decode(value.data)

        button = (
            ButtonState(sample.button.pressed, sample.button.press_point)
            if sample.HasField("button")
            else None
        )

        return InputAction(
            time_ns=time_ns,
            name=sample.name,
            binding_paths=binding_paths,
            type=input_action_type,
            value=value,
            button=button,
        )
