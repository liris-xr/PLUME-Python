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

from plume.decoder.record_metadata_decoder import find_keyframe_offset
from plume.decoder.sample_stream_reader import SampleStreamReader
from plume.proxy.unity.asset import Asset
from plume.proxy.unity.frame import Frame
from plume.proxy.unity.scene import Scene
from plume.proxy.unity.game_object import GameObject
from plume.proxy.unity.component import Component
from plume.proxy.unity.component.transform import Transform

from google.protobuf import symbol_database

from uuid import UUID
from warnings import warn

from typing import TypeVar, Type, Iterator, Optional, List, Tuple

symbol_database = symbol_database.Default()

NULL_GUID = UUID(int=0)
TV = TypeVar("TV", bound=Component)


class FrameDecoder(Iterator[Frame]):
    """Decodes the frames of a record, as the state of the scenes after each.

    The same frame object is updated and returned at each step.
    """

    _stream_reader: SampleStreamReader
    _decoded_frame: Frame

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

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

    def close(self):
        self._stream_reader.close()

    def __next__(self) -> Frame:
        while True:
            frame_sample, time_ns = self._stream_reader.parse_next(FrameSample)

            if frame_sample is None:
                raise StopIteration

            self._decoded_frame._xritk_interactions._clear()
            decode_frame(self._decoded_frame, frame_sample, time_ns)

            # Frames before the start only build the state.
            if self._start_ns is None or time_ns >= self._start_ns:
                return self._decoded_frame


def decode_frame(frame: Frame, frame_sample: FrameSample, time_ns: int):
    frame._frame_number = frame_sample.frame_number
    frame._time_ns = time_ns

    for data in frame_sample.data:
        # Samples of types without a decoder are not part of the frame model.
        try:
            data_type = symbol_database.GetSymbol(data.TypeName())
            frame_data_decoder = get_frame_data_decoder(data_type)
        except KeyError:
            continue

        try:
            parsed_data = data_type()
            success = data.Unpack(parsed_data)

            if not success:
                raise ValueError(
                    f"Error while unpacking data with type {data.TypeName()}"
                )

            frame_data_decoder.decode(frame, parsed_data)

        except Exception:
            warn(
                f"Unable to decode data with type {data.TypeName()}. Skipping."
            )
            continue

    _apply_sibling_indices(frame._pending_sibling_indices)
    frame._pending_sibling_indices.clear()


def _apply_sibling_indices(pending: List[Tuple[Transform, int]]):
    """Places the moved transforms at their recorded index.

    Only moved transforms record their index, a position among the final
    siblings, some of which are created or parented later in the frame. Once
    the frame is decoded, the moved ones go after their siblings, which keep
    their order, then to their index in increasing order.
    """
    moved = [(t, index) for t, index in pending if t in t._siblings()]

    for t, _ in moved:
        t._siblings().remove(t)
        t._siblings().append(t)

    for t, index in sorted(moved, key=lambda m: m[1]):
        t._siblings().remove(t)
        t._siblings().insert(index, t)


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

    transform = game_object.components.with_guid(game_object_id.transform_guid)

    if transform is None:
        transform = Transform(
            guid=game_object_id.transform_guid,
            game_object=game_object,
        )
        game_object.components._add(transform)

    return game_object


def get_or_create_component(
    frame: Frame,
    component_id: ComponentIdentifier,
    component_proxy_type: Type[TV],
) -> Optional[TV]:
    """Returns the component, created if unknown, or None if it has another
    type."""
    game_object = get_or_create_game_object(frame, component_id.game_object)

    if game_object is None:
        return None

    component = game_object.components.with_guid(component_id.guid)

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

    component = component_proxy_type(
        guid=component_guid,
        game_object=game_object,
    )
    game_object.components._add(component)
    return component


def get_or_create_asset(frame: Frame, asset_id: AssetIdentifier) -> None:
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
    root = (
        transform
        if transform is not None and transform._parent is None
        else None
    )
    _detach(root)

    if game_object.scene is not None:
        game_object.scene.game_objects._remove_by_guid(game_object.guid)

    if scene is not None:
        scene.game_objects._add(game_object)

    game_object._scene = scene
    _attach(root)


def set_parent(transform: Transform, parent: Optional[Transform]):
    if transform._parent is parent:
        return

    _detach(transform)
    transform._parent = parent
    _attach(transform)
    transform._invalidate_cached_world_matrix()


# A transform is listed among its siblings: its parent's children, or its
# scene's roots.
def _detach(transform: Optional[Transform]):
    if transform is not None and transform in transform._siblings():
        transform._siblings().remove(transform)


def _attach(transform: Optional[Transform]):
    if transform is not None:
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


def destroy_component(frame: Frame, component_id: ComponentIdentifier) -> bool:
    game_object = frame.game_objects.with_guid(component_id.game_object.guid)

    if game_object is None:
        return False

    component = game_object.components.with_guid(component_id.guid)

    if component is None:
        return False

    if isinstance(component, Transform):
        _detach(component)

    return game_object.components._remove_by_guid(component.guid)
