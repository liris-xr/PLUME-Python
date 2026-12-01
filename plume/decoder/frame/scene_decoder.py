from plume.decoder.frame.frame_data_decoder import FrameDataDecoder
from plume.decoder.frame.frame_data_decoder_registry import (
    register_frame_data_decoder,
)
from plume.sample.unity.scene_pb2 import (
    LoadScene,
    UnloadScene,
    ChangeActiveScene,
)

from plume.proxy.unity.frame import Frame
from plume.decoder.frame.frame_decoder import (
    get_or_create_scene,
    destroy_scene,
)


@register_frame_data_decoder(LoadScene)
class LoadSceneDecoder(FrameDataDecoder[LoadScene]):
    def decode(self, frame: Frame, data: LoadScene):
        get_or_create_scene(frame, data.scene)


@register_frame_data_decoder(UnloadScene)
class UnloadSceneDecoder(FrameDataDecoder[UnloadScene]):
    def decode(self, frame: Frame, data: UnloadScene):
        destroy_scene(frame, data.scene)


@register_frame_data_decoder(ChangeActiveScene)
class ChangeActiveSceneDecoder(FrameDataDecoder[ChangeActiveScene]):
    def decode(self, frame: Frame, data: ChangeActiveScene):
        frame._active_scene = get_or_create_scene(frame, data.scene)
