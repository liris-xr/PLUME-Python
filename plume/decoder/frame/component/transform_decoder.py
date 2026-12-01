from plume.decoder.frame.frame_data_decoder import FrameDataDecoder
from plume.decoder.frame.frame_data_decoder_registry import (
    register_frame_data_decoder,
)
from plume.sample.unity.transform_pb2 import (
    TransformCreate,
    TransformUpdate,
    TransformDestroy,
)
from plume.sample.unity.ui.rect_transform_pb2 import (
    RectTransformCreate,
    RectTransformUpdate,
    RectTransformDestroy,
)

from plume.proxy.common.vector3 import Vector3
from plume.proxy.common.quaternion import Quaternion
from plume.proxy.unity.frame import Frame
from plume.proxy.unity.component.transform import Transform
from plume.decoder.frame.frame_decoder import (
    get_or_create_component,
    destroy_component,
    set_parent,
    store_state,
)


@register_frame_data_decoder(TransformCreate)
@register_frame_data_decoder(RectTransformCreate)
class TransformCreateDecoder(FrameDataDecoder[TransformCreate]):
    def decode(self, frame: Frame, data: TransformCreate) -> Frame:
        get_or_create_component(frame, data.component, Transform)


# A rect transform is decoded as a transform: its local position is recorded
# with its layout, kept in its state.
@register_frame_data_decoder(TransformUpdate)
@register_frame_data_decoder(RectTransformUpdate)
class TransformUpdateDecoder(FrameDataDecoder[TransformUpdate]):
    def decode(self, frame: Frame, data: TransformUpdate):
        t = get_or_create_component(frame, data.component, Transform)

        if t is None:
            return

        if data.HasField("parent_transform"):
            parent = get_or_create_component(
                frame, data.parent_transform, Transform
            )
            set_parent(t, parent)

        if data.HasField("sibling_idx"):
            frame._pending_sibling_indices.append((t, data.sibling_idx))

        if data.HasField("local_position"):
            t._local_position = Vector3(
                data.local_position.x,
                data.local_position.y,
                data.local_position.z,
            )
            t._invalidate_cached_world_matrix()

        if data.HasField("local_rotation"):
            t._local_rotation = Quaternion(
                data.local_rotation.x,
                data.local_rotation.y,
                data.local_rotation.z,
                data.local_rotation.w,
            )
            t._invalidate_cached_world_matrix()

        if data.HasField("local_scale"):
            t._local_scale = Vector3(
                data.local_scale.x, data.local_scale.y, data.local_scale.z
            )
            t._invalidate_cached_world_matrix()

        if isinstance(data, RectTransformUpdate):
            store_state(t, data)


@register_frame_data_decoder(TransformDestroy)
@register_frame_data_decoder(RectTransformDestroy)
class TransformDestroyDecoder(FrameDataDecoder[TransformDestroy]):
    def decode(self, frame: Frame, data: TransformDestroy):
        destroy_component(frame, data.component)
