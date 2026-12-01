from plume.sample.unity.frame_pb2 import Frame as FrameSample
from plume.sample.unity.identifiers_pb2 import (
    SceneIdentifier,
    GameObjectIdentifier,
    ComponentIdentifier,
    AssetIdentifier,
)

from plume.decoder.frame.frame_data_decoder_registry import (
    get_frame_data_decoder,
)
from plume.decoder.frame.generic import (
    Kind,
    classify,
    merge,
    state_key,
    type_name_of,
)

from plume.decoder.record_metadata_decoder import find_keyframe_offset
from plume.decoder.sample_stream_reader import (
    SampleStreamReader,
    find_message_type,
)
from plume.proxy.unity.asset import Asset
from plume.proxy.collection import to_uuid
from plume.proxy.state import HasState
from plume.proxy.unity.frame import ComponentEvent, Frame
from plume.proxy.unity.scene import Scene
from plume.proxy.unity.game_object import GameObject
from plume.proxy.unity.component import Component
from plume.proxy.unity.component.generic_component import GenericComponent
from plume.proxy.unity.component.transform import Transform

from google.protobuf.message import Message

import functools
from uuid import UUID
from warnings import warn

from typing import Callable, TypeVar, Type, Iterator, Optional, Tuple

NULL_GUID = UUID(int=0)
TV = TypeVar("TV", bound=Component)


class FrameDecoder(Iterator[Frame]):
    """Decodes the frames of a record, as the state of the scenes after each.

    The same frame object is updated and returned at each step.
    """

    _stream_reader: SampleStreamReader
    _decoded_frame: Frame
    # Read but not decoded yet: the frame after the target of decode_until.
    _next_sample: Optional[Tuple[Optional[FrameSample], Optional[int]]]
    _decoded_any: bool

    def __init__(self, filepath: str, start_ns: Optional[int] = None):
        """
        Args:
            filepath: The record file.
            start_ns: Time of the first frame to return. Decoding starts from
                the last keyframe before it, when the record has keyframes.
        """
        self._filepath = filepath
        self._start_ns = start_ns
        offset = (
            0 if start_ns is None else find_keyframe_offset(filepath, start_ns)
        )
        self._stream_reader = SampleStreamReader.open(self._filepath, offset)
        self._decoded_frame = Frame()
        self._next_sample = None
        self._decoded_any = False

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

    def close(self):
        self._stream_reader.close()

    def __next__(self) -> Frame:
        while True:
            frame_sample, time_ns = self._peek()

            if frame_sample is None:
                raise StopIteration

            self._decode_next()

            # Frames before the start only build the state.
            if self._start_ns is None or time_ns >= self._start_ns:
                return self._decoded_frame

    def decode_until(
        self, time_ns: Optional[int] = None, frame_number: Optional[int] = None
    ) -> Optional[Frame]:
        """Decodes the frames up to the time or the frame number, included.

        Returns:
            The state after the last decoded frame, or None if no frame was
            decoded yet.
        """
        while True:
            frame_sample, frame_time_ns = self._peek()
            if (
                frame_sample is None
                or (time_ns is not None and frame_time_ns > time_ns)
                or (
                    frame_number is not None
                    and frame_sample.frame_number > frame_number
                )
            ):
                return self.decoded_frame
            self._decode_next()

    @property
    def decoded_frame(self) -> Optional[Frame]:
        """The state after the last decoded frame, or None if none was."""
        return self._decoded_frame if self._decoded_any else None

    def _peek(self) -> Tuple[Optional[FrameSample], Optional[int]]:
        if self._next_sample is None:
            self._next_sample = self._stream_reader.parse_next(FrameSample)
        return self._next_sample

    def _decode_next(self):
        frame_sample, time_ns = self._peek()
        self._next_sample = None
        decode_frame(self._decoded_frame, frame_sample, time_ns)
        self._decoded_any = True


def decode_frame(frame: Frame, frame_sample: FrameSample, time_ns: int):
    frame._frame_number = frame_sample.frame_number
    frame._time_ns = time_ns
    frame._events.clear()
    frame._xritk_interactions._clear()

    for data in frame_sample.data:
        handler = _get_handler(data.type_url)
        if handler is None:
            continue

        message_type, decode = handler
        try:
            decode(frame, message_type.FromString(data.value))
        except Exception as e:
            warn(
                f"Unable to decode data with type {data.TypeName()} ({e!r})."
                " Skipping."
            )

    _apply_sibling_indices(frame)


Handler = Callable[[Frame, Message], None]


@functools.cache
def _get_handler(type_url: str) -> Optional[Tuple[Type[Message], Handler]]:
    """Returns the class and the decoding function of a frame data type: its
    typed decoder, else the generic one of its kind."""
    type_name = type_url.rsplit("/", 1)[-1]
    message_type = find_message_type(type_name)
    if message_type is None:
        warn(f"Unknown frame data type {type_name}. Skipping.")
        return None

    try:
        return message_type, get_frame_data_decoder(message_type).decode
    except KeyError:
        pass

    decode = _GENERIC_DECODERS.get(classify(message_type.DESCRIPTOR))
    if decode is None:
        warn(f"No decoder for frame data type {type_name}. Skipping.")
        return None
    return message_type, decode


def _apply_sibling_indices(frame: Frame):
    """Places the moved transforms at their recorded index.

    Only moved transforms record their index, a position among the final
    siblings, some of which are created or parented later in the frame. Once
    the frame is decoded, the moved ones go after their siblings, which keep
    their order, then to their index in increasing order.
    """
    moved = {
        t: index
        for t, index in frame._pending_sibling_indices
        if t in t._siblings()
    }
    frame._pending_sibling_indices.clear()

    for t in moved:
        siblings = t._siblings()
        siblings.remove(t)
        siblings.append(t)

    for t, index in sorted(moved.items(), key=lambda m: m[1]):
        siblings = t._siblings()
        siblings.remove(t)
        siblings.insert(index, t)


def get_or_create_scene(
    frame: Frame, scene_id: SceneIdentifier
) -> Optional[Scene]:
    """Returns the loaded scene instance, created if not loaded yet.

    Keyframes record the loads of every loaded scene again: a load of a loaded
    scene returns it.
    """
    scene = frame.scenes.with_runtime_id(scene_id.runtime_id)

    if scene is None:
        scene_guid = UUID(scene_id.guid)

        if scene_guid == NULL_GUID:
            return None

        scene = Scene(
            guid=scene_guid,
            name=scene_id.name,
            asset_bundle_path=scene_id.asset_bundle_path,
            runtime_id=scene_id.runtime_id,
        )
        frame.scenes._add(scene)

    return scene


def get_or_create_game_object(
    frame: Frame, game_object_id: GameObjectIdentifier
) -> Optional[GameObject]:
    """Returns the game object with its transform, created if unknown.

    Its scene is set by GameObjectUpdate.scene, recorded with its creation.
    """
    game_object = frame.game_objects.with_guid(game_object_id.guid)

    if game_object is None:
        game_object_guid = UUID(game_object_id.guid)

        if game_object_guid == NULL_GUID:
            return None

        game_object = GameObject(guid=game_object_guid)
        frame.game_objects._add(game_object)

    if to_uuid(game_object_id.transform_guid) not in frame._components:
        _add_component(
            frame,
            Transform(
                guid=game_object_id.transform_guid, game_object=game_object
            ),
        )

    return game_object


def get_or_create_component(
    frame: Frame,
    component_id: ComponentIdentifier,
    component_proxy_type: Type[TV],
) -> Optional[TV]:
    """Returns the component, created if unknown, or None if it has another
    type.

    A component of any type is requested as Component, and created as a
    GenericComponent if unknown.
    """
    component = frame._components.get(to_uuid(component_id.guid))

    if component is None:
        game_object = get_or_create_game_object(
            frame, component_id.game_object
        )

        if game_object is None:
            return None

        # Creating a game object creates its transform.
        component = frame._components.get(to_uuid(component_id.guid))

    if component is not None:
        if isinstance(component, component_proxy_type):
            return component

        warn(
            f"Found component with guid {component_id.guid} but it is not of the expected type {component_proxy_type.__name__}"
        )
        return None

    component_guid = UUID(component_id.guid)

    if component_guid == NULL_GUID:
        return None

    if component_proxy_type is Component:
        component_proxy_type = GenericComponent

    component = component_proxy_type(
        guid=component_guid,
        game_object=game_object,
    )
    _add_component(frame, component)
    return component


def _add_component(frame: Frame, component: Component):
    component.game_object.components._add(component)
    frame._components[component.guid] = component


def get_or_create_asset(
    frame: Frame, asset_id: AssetIdentifier
) -> Optional[Asset]:
    asset = frame.assets.with_guid(asset_id.guid)

    if asset is None:
        asset_uuid = UUID(asset_id.guid)

        if asset_uuid == NULL_GUID:
            return None

        asset = Asset(
            guid=asset_uuid,
            asset_bundle_path=asset_id.asset_bundle_path,
        )
        frame.assets._add(asset)

    return asset


def move_game_object_to_scene(game_object: GameObject, scene: Optional[Scene]):
    if game_object.scene is scene:
        return

    # Only a root moves among the roots: the scenes of its descendants are
    # recorded too, and they keep their place under their parent.
    transform = game_object.transform
    is_root = transform is not None and transform._parent is None
    if is_root:
        _detach(transform)

    if game_object.scene is not None:
        game_object.scene.game_objects._remove_by_guid(game_object.guid)

    if scene is not None:
        scene.game_objects._add(game_object)

    game_object._scene = scene
    if is_root:
        _attach(transform)


def set_parent(transform: Transform, parent: Optional[Transform]) -> None:
    """Reparents the transform, last among its new siblings."""
    if transform._parent is parent:
        return

    _detach(transform)
    transform._parent = parent
    _attach(transform)
    transform._invalidate_cached_world_matrix()


def _detach(transform: Optional[Transform]):
    if transform is not None and transform in transform._siblings():
        transform._siblings().remove(transform)


def _attach(transform: Transform):
    transform._siblings().append(transform)


def destroy_scene(frame: Frame, scene_id: SceneIdentifier) -> bool:
    scene = frame.scenes.with_runtime_id(scene_id.runtime_id)

    if scene is None:
        return False

    # Unloading destroys the scene's game objects.
    for game_object in list(scene.game_objects):
        _destroy(frame, game_object)

    if frame.active_scene is scene:
        frame._active_scene = None

    frame.scenes._remove(scene)
    return True


def destroy_game_object(
    frame: Frame, game_object_id: GameObjectIdentifier
) -> bool:
    game_object = frame.game_objects.with_guid(game_object_id.guid)

    if game_object is None:
        return False

    _destroy(frame, game_object)
    return True


def _destroy(frame: Frame, game_object: GameObject):
    _detach(game_object.transform)
    move_game_object_to_scene(game_object, None)
    frame.game_objects._remove_by_guid(game_object.guid)
    for component in game_object.components:
        del frame._components[component.guid]


def find_component(
    frame: Frame, component_id: ComponentIdentifier
) -> Optional[Component]:
    return frame._components.get(to_uuid(component_id.guid))


def destroy_component(frame: Frame, component_id: ComponentIdentifier) -> bool:
    component = find_component(frame, component_id)

    if component is None:
        return False

    if isinstance(component, Transform):
        _detach(component)

    del frame._components[component.guid]
    return component.game_object.components._remove_by_guid(component.guid)


def store_state(proxy: HasState, message: Message) -> None:
    """Merges the message into the state of the proxy that it updates."""
    key = state_key(message)
    # Re-inserted last: the most recently updated state is read first.
    proxy._states[key] = merge(proxy._states.pop(key, None), message)


def _create_component(frame: Frame, message: Message):
    component = get_or_create_component(frame, message.component, Component)

    if component is None:
        return

    type_name = type_name_of(message.DESCRIPTOR)
    if type_name not in component._type_names:
        component._type_names.append(type_name)

    # Some creations record settings, e.g. whether a shadow is an outline.
    if len(message.DESCRIPTOR.fields) > 1:
        store_state(component, message)


def _update_component(frame: Frame, message: Message):
    component = get_or_create_component(frame, message.component, Component)

    if component is not None:
        store_state(component, message)


def _add_component_event(frame: Frame, message: Message):
    component = find_component(frame, message.component)
    frame._events.append(ComponentEvent(component, message))


def _destroy_component(frame: Frame, message: Message):
    destroy_component(frame, message.component)


def _asset_id(message: Message) -> AssetIdentifier:
    return getattr(message, message.DESCRIPTOR.fields[0].name)


def _update_asset(frame: Frame, message: Message):
    asset = get_or_create_asset(frame, _asset_id(message))

    if asset is not None:
        store_state(asset, message)


def _destroy_asset(frame: Frame, message: Message):
    frame.assets._remove_by_guid(_asset_id(message).guid)


_GENERIC_DECODERS: dict[Kind, Handler] = {
    Kind.COMPONENT_CREATE: _create_component,
    Kind.COMPONENT_DESTROY: _destroy_component,
    Kind.COMPONENT_UPDATE: _update_component,
    Kind.COMPONENT_EVENT: _add_component_event,
    Kind.ASSET_CREATE: _update_asset,
    Kind.ASSET_UPDATE: _update_asset,
    Kind.ASSET_DESTROY: _destroy_asset,
    Kind.GLOBAL: store_state,
}
