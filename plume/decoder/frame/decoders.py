"""Decoding of the frame samples into the state of a frame.

Samples identifying game objects and scenes, and transforms, have typed
decoders. Every other sample is decoded generically, after its kind.
"""

from __future__ import annotations

import functools
from collections.abc import Callable
from warnings import warn

from google.protobuf.message import Message

from plume.decoder.frame.generic import Kind, classify, type_name_of
from plume.decoder.frame.scene_graph import (
    destroy_component,
    destroy_game_object,
    destroy_scene,
    find_component,
    get_or_create_asset,
    get_or_create_component,
    get_or_create_game_object,
    get_or_create_scene,
    move_game_object_to_scene,
    set_parent,
    store_state,
)
from plume.decoder.sample_stream_reader import find_message_type
from plume.proxy.common.quaternion import Quaternion
from plume.proxy.common.vector3 import Vector3
from plume.proxy.unity.component import Component
from plume.proxy.unity.component.transform import Transform
from plume.proxy.unity.frame import ComponentEvent, Frame
from plume.proxy.unity.xritk_interaction import (
    XRITKInteraction,
    XRITKInteractionType,
)
from plume.sample.unity.game_object_pb2 import (
    GameObjectCreate,
    GameObjectDestroy,
    GameObjectUpdate,
)
from plume.sample.unity.identifiers_pb2 import AssetDataReference
from plume.sample.unity.scene_pb2 import (
    ChangeActiveScene,
    LoadScene,
    UnloadScene,
)
from plume.sample.unity.transform_pb2 import TransformCreate, TransformUpdate
from plume.sample.unity.ui.rect_transform_pb2 import (
    RectTransformCreate,
    RectTransformUpdate,
)
from plume.sample.unity.xritk.xritk_interaction_pb2 import (
    XRITKInteraction as XRITKInteractionSample,
)

Decoder = Callable[[Frame, Message], None]


def _update_game_object(frame: Frame, data: GameObjectUpdate):
    game_object = get_or_create_game_object(frame, data.id)
    if game_object is None:
        return
    if data.HasField("name"):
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


def _change_active_scene(frame: Frame, data: ChangeActiveScene):
    frame._active_scene = get_or_create_scene(frame, data.scene)


def _update_transform(frame: Frame, data: TransformUpdate):
    """Decodes a transform update, or a rect transform update, whose layout
    is kept in its state."""
    t = get_or_create_component(frame, data.component, Transform)
    if t is None:
        return

    if data.HasField("parent_transform"):
        set_parent(
            t, get_or_create_component(frame, data.parent_transform, Transform)
        )
    if data.HasField("sibling_idx"):
        frame._pending_sibling_indices.append((t, data.sibling_idx))
    if data.HasField("local_position"):
        p = data.local_position
        t._local_position = Vector3(p.x, p.y, p.z)
    if data.HasField("local_rotation"):
        r = data.local_rotation
        t._local_rotation = Quaternion(r.x, r.y, r.z, r.w)
    if data.HasField("local_scale"):
        s = data.local_scale
        t._local_scale = Vector3(s.x, s.y, s.z)
    t._invalidate_cached_world_matrix()

    if isinstance(data, RectTransformUpdate):
        store_state(t, data)


def _add_xritk_interaction(frame: Frame, data: XRITKInteractionSample):
    frame.xritk_interactions._add(
        XRITKInteraction(
            get_or_create_component(frame, data.interactor),
            get_or_create_component(frame, data.interactable),
            XRITKInteractionType(data.type),
        )
    )


def _create_component(
    frame: Frame, data: Message, proxy_type: type[Component] = Component
):
    component = get_or_create_component(frame, data.component, proxy_type)
    if component is None:
        return
    type_name = type_name_of(data.DESCRIPTOR)
    if type_name not in component._type_names:
        component._type_names.append(type_name)
    # Some creations record settings, e.g. whether a shadow is an outline.
    if len(data.DESCRIPTOR.fields) > 1:
        store_state(component, data)


def _update_component(frame: Frame, data: Message):
    component = get_or_create_component(frame, data.component)
    if component is not None:
        store_state(component, data)


def _add_component_event(frame: Frame, data: Message):
    frame._events.append(
        ComponentEvent(find_component(frame, data.component), data)
    )


def _asset_id(data: Message):
    return getattr(data, data.DESCRIPTOR.fields[0].name)


def _update_asset(frame: Frame, data: Message):
    asset = get_or_create_asset(frame, _asset_id(data))
    if asset is not None:
        store_state(asset, data)


def _create_transform(frame: Frame, data: Message):
    _create_component(frame, data, Transform)


TYPED_DECODERS: dict[type[Message], Decoder] = {
    GameObjectCreate: lambda f, d: get_or_create_game_object(f, d.id),
    GameObjectUpdate: _update_game_object,
    GameObjectDestroy: lambda f, d: destroy_game_object(f, d.id),
    LoadScene: lambda f, d: get_or_create_scene(f, d.scene),
    UnloadScene: lambda f, d: destroy_scene(f, d.scene),
    ChangeActiveScene: _change_active_scene,
    TransformCreate: _create_transform,
    RectTransformCreate: _create_transform,
    TransformUpdate: _update_transform,
    RectTransformUpdate: _update_transform,
    XRITKInteractionSample: _add_xritk_interaction,
    # A keyframe's reference to an asset's data written earlier: frames are
    # decoded in order, so that data is already decoded.
    AssetDataReference: lambda f, d: None,
}

GENERIC_DECODERS: dict[Kind, Decoder] = {
    Kind.COMPONENT_CREATE: _create_component,
    Kind.COMPONENT_DESTROY: lambda f, d: destroy_component(f, d.component),
    Kind.COMPONENT_UPDATE: _update_component,
    Kind.COMPONENT_EVENT: _add_component_event,
    Kind.ASSET_CREATE: _update_asset,
    Kind.ASSET_UPDATE: _update_asset,
    Kind.ASSET_DESTROY: lambda f, d: f.assets._remove_by_guid(
        f._declarations.guid(_asset_id(d))
    ),
    Kind.GLOBAL: store_state,
}


@functools.cache
def get_decoder(type_url: str) -> tuple[type[Message], Decoder] | None:
    """Returns the class and the decoder of a frame sample type, or None if
    the type is unknown.

    Cached by type URL, not name: frame decoding looks it up for every
    sample, and parsing the name each time is slower.
    """
    type_name = type_url.rsplit("/", 1)[-1]
    message_type = find_message_type(type_name)
    if message_type is None:
        warn(f"Unknown frame data type {type_name}. Skipping.")
        return None

    decoder = TYPED_DECODERS.get(message_type) or GENERIC_DECODERS.get(
        classify(message_type.DESCRIPTOR)
    )
    if decoder is None:
        warn(f"No decoder for frame data type {type_name}. Skipping.")
        return None
    return message_type, decoder
