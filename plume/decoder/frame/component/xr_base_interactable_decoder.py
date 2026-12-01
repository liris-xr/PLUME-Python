from plume.decoder.frame.frame_data_decoder import FrameDataDecoder
from plume.decoder.frame.frame_data_decoder_registry import (
    register_frame_data_decoder,
)
from plume.sample.unity.xritk.xr_base_interactable_pb2 import (
    XRBaseInteractableCreate,
    XRBaseInteractableUpdate,
    XRBaseInteractableDestroy,
)

from plume.proxy.unity.frame import Frame
from plume.proxy.unity.component.xr_base_interactable import XRBaseInteractable
from plume.proxy.unity.component.xr_base_interactor import XRBaseInteractor
from plume.decoder.frame.frame_decoder import (
    get_or_create_component,
    destroy_component,
)


@register_frame_data_decoder(XRBaseInteractableCreate)
class XRBaseInteractableCreateDecoder(
    FrameDataDecoder[XRBaseInteractableCreate]
):
    def decode(self, frame: Frame, data: XRBaseInteractableCreate) -> Frame:
        get_or_create_component(frame, data.component, XRBaseInteractable)


@register_frame_data_decoder(XRBaseInteractableUpdate)
class XRBaseInteractableUpdateDecoder(
    FrameDataDecoder[XRBaseInteractableUpdate]
):
    def decode(self, frame: Frame, data: XRBaseInteractableUpdate):
        interactable = get_or_create_component(
            frame, data.component, XRBaseInteractable
        )

        if interactable is None:
            return

        if data.HasField("enabled"):
            interactable._enabled = data.enabled
        if data.HasField("hovering"):
            interactable._hovering_interactors = _interactors(
                frame, data.hovering
            )
        if data.HasField("selecting"):
            interactable._selecting_interactors = _interactors(
                frame, data.selecting
            )


def _interactors(
    frame: Frame, interactors: XRBaseInteractableUpdate.Interactors
) -> tuple[XRBaseInteractor, ...]:
    resolved = (
        get_or_create_component(frame, identifier, XRBaseInteractor)
        for identifier in interactors.ids
    )
    return tuple(i for i in resolved if i is not None)


@register_frame_data_decoder(XRBaseInteractableDestroy)
class XRBaseInteractableDestroyDecoder(
    FrameDataDecoder[XRBaseInteractableDestroy]
):
    def decode(self, frame: Frame, data: XRBaseInteractableDestroy):
        destroy_component(frame, data.component)
