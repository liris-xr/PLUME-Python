from plume.decoder.frame.frame_data_decoder import FrameDataDecoder
from plume.decoder.frame.frame_data_decoder_registry import (
    register_frame_data_decoder,
)
from plume.decoder.frame.frame_decoder import get_or_create_component
from plume.proxy.unity.component import Component
from plume.proxy.unity.frame import Frame
from plume.proxy.unity.xritk_interaction import (
    XRITKInteraction,
    XRITKInteractionType,
)
from plume.sample.unity.xritk.xritk_interaction_pb2 import (
    XRITKInteraction as XRITKInteractionSample,
)


@register_frame_data_decoder(XRITKInteractionSample)
class XRITKInteractionDecoder(FrameDataDecoder[XRITKInteractionSample]):
    def decode(self, frame: Frame, data: XRITKInteractionSample):
        interaction = XRITKInteraction(
            interactor=get_or_create_component(
                frame, data.interactor, Component
            ),
            interactable=get_or_create_component(
                frame, data.interactable, Component
            ),
            type=XRITKInteractionType(data.type),
        )
        frame.xritk_interactions._add(interaction)
