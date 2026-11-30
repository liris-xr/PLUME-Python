from plume.decoder.frame.frame_data_decoder import FrameDataDecoder
from plume.decoder.frame.frame_data_decoder_registry import (
    register_frame_data_decoder,
)
from plume.sample.unity.game_object_pb2 import (
    GameObjectCreate,
    GameObjectUpdate,
    GameObjectDestroy,
)

from plume.proxy.unity.frame import Frame
from plume.decoder.frame.frame_decoder import (
    get_or_create_game_object,
    get_or_create_scene,
    destroy_game_object,
    move_game_object_to_scene,
)


@register_frame_data_decoder(GameObjectCreate)
class GameObjectCreateDecoder(FrameDataDecoder[GameObjectCreate]):
    def decode(self, frame: Frame, data: GameObjectCreate) -> Frame:
        get_or_create_game_object(frame, data.id)


@register_frame_data_decoder(GameObjectUpdate)
class GameObjectUpdateDecoder(FrameDataDecoder[GameObjectUpdate]):
    def decode(self, frame: Frame, data: GameObjectUpdate):
        game_object = get_or_create_game_object(frame, data.id)

        if game_object is None:
            return

        if data.HasField("name"):
            frame.game_objects._rename(game_object, data.name)
            if game_object.scene is not None:
                game_object.scene.game_objects._rename(game_object, data.name)
            game_object._name = data.name

        if data.HasField("tag"):
            game_object._tag = data.tag

        if data.HasField("layer"):
            game_object._layer = data.layer

        if data.HasField("active"):
            game_object._active = data.active

        if data.HasField("scene"):
            move_game_object_to_scene(
                game_object, get_or_create_scene(frame, data.scene)
            )


@register_frame_data_decoder(GameObjectDestroy)
class GameObjectDestroyDecoder(FrameDataDecoder[GameObjectDestroy]):
    def decode(self, frame: Frame, data: GameObjectDestroy):
        destroy_game_object(frame, data.id)
