"""Changes of the scenes, game objects, components and assets of a frame."""

from __future__ import annotations

from typing import Optional, Type, TypeVar
from uuid import UUID
from warnings import warn

from google.protobuf.message import Message

from plume.decoder.declarations import NULL_GUID
from plume.decoder.frame.generic import merge, state_key
from plume.proxy.collection import to_uuid
from plume.proxy.state import HasState
from plume.proxy.unity.asset import Asset
from plume.proxy.unity.component import Component, GenericComponent
from plume.proxy.unity.component.transform import Transform
from plume.proxy.unity.frame import Frame
from plume.proxy.unity.game_object import GameObject
from plume.proxy.unity.scene import Scene
from plume.sample.unity.identifiers_pb2 import (
    AssetIdentifier,
    ComponentIdentifier,
    GameObjectIdentifier,
    SceneIdentifier,
)

TC = TypeVar("TC", bound=Component)


def _new_guid(guid: str) -> Optional[UUID]:
    """Returns the guid of a new object, or None for the null guid."""
    uuid = UUID(guid)
    return None if uuid == NULL_GUID else uuid


def get_or_create_scene(
    frame: Frame, scene_id: SceneIdentifier
) -> Optional[Scene]:
    """Returns the loaded scene instance, created if not loaded yet.

    Keyframes record the loads of every loaded scene again: a load of a loaded
    scene returns it.
    """
    scene = frame.scenes.with_runtime_id(scene_id.runtime_id)
    if scene is None and (guid := _new_guid(scene_id.guid)) is not None:
        scene = Scene(
            guid,
            scene_id.name,
            scene_id.asset_bundle_path,
            scene_id.runtime_id,
        )
        frame.scenes._add(scene)
    return scene


def get_or_create_game_object(
    frame: Frame, game_object_id: GameObjectIdentifier
) -> Optional[GameObject]:
    """Returns the game object with its transform, created if unknown."""
    declaration = frame._declarations.get(game_object_id)
    if declaration is None:
        return None
    game_object = frame.game_objects.with_guid(declaration.guid)
    if game_object is None:
        game_object = GameObject(to_uuid(declaration.guid))
        frame.game_objects._add(game_object)

    if to_uuid(declaration.transform_guid) not in frame._components:
        _add_component(
            frame, Transform(declaration.transform_guid, game_object)
        )
    return game_object


def get_or_create_component(
    frame: Frame,
    component_id: ComponentIdentifier,
    proxy_type: Type[TC] = Component,
) -> Optional[TC]:
    """Returns the component, created if unknown, or None if it has another
    type.

    A component of any type is requested as Component, and created as a
    GenericComponent if unknown.
    """
    declaration = frame._declarations.get(component_id)
    if declaration is None:
        return None
    component = find_component(frame, component_id)
    if component is None:
        game_object = get_or_create_game_object(frame, declaration.game_object)
        if game_object is None:
            return None
        # Creating a game object creates its transform.
        component = find_component(frame, component_id)

    if component is not None:
        if isinstance(component, proxy_type):
            return component
        warn(f"Component {declaration.guid} is not a {proxy_type.__name__}.")
        return None

    if proxy_type is Component:
        proxy_type = GenericComponent
    component = proxy_type(declaration.guid, game_object)
    _add_component(frame, component)
    return component


def find_component(
    frame: Frame, component_id: ComponentIdentifier
) -> Optional[Component]:
    return frame._components.get(frame._declarations.guid(component_id))


def _add_component(frame: Frame, component: Component):
    component.game_object.components._add(component)
    frame._components[component.guid] = component


def get_or_create_asset(
    frame: Frame, asset_id: AssetIdentifier
) -> Optional[Asset]:
    declaration = frame._declarations.get(asset_id)
    if declaration is None:
        return None
    asset = frame.assets.with_guid(declaration.guid)
    if asset is None:
        asset = Asset(to_uuid(declaration.guid), declaration.asset_bundle_path)
        frame.assets._add(asset)
    return asset


def store_state(proxy: HasState, message: Message):
    """Merges the message into the state of the proxy that it updates."""
    key = state_key(message)
    # Re-inserted last: the most recently updated state is read first.
    proxy._states[key] = merge(proxy._states.pop(key, None), message)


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


def set_parent(transform: Transform, parent: Optional[Transform]):
    """Reparents the transform, last among its new siblings."""
    if transform._parent is parent:
        return
    _detach(transform)
    transform._parent = parent
    _attach(transform)
    transform._invalidate_cached_world_matrix()


def apply_sibling_indices(frame: Frame):
    """Places the transforms moved during the frame at their recorded index.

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
        _detach(t)
        _attach(t)
    for t, index in sorted(moved.items(), key=lambda m: m[1]):
        _detach(t)
        t._siblings().insert(index, t)


def _detach(transform: Optional[Transform]):
    if transform is not None and transform in transform._siblings():
        transform._siblings().remove(transform)


def _attach(transform: Transform):
    transform._siblings().append(transform)


def destroy_scene(frame: Frame, scene_id: SceneIdentifier):
    """Unloads the scene, destroying its game objects."""
    scene = frame.scenes.with_runtime_id(scene_id.runtime_id)
    if scene is None:
        return
    for game_object in list(scene.game_objects):
        _destroy(frame, game_object)
    if frame.active_scene is scene:
        frame._active_scene = None
    frame.scenes._remove(scene)


def destroy_game_object(frame: Frame, game_object_id: GameObjectIdentifier):
    game_object = frame.game_objects.with_guid(
        frame._declarations.guid(game_object_id)
    )
    if game_object is not None:
        _destroy(frame, game_object)


def _destroy(frame: Frame, game_object: GameObject):
    _detach(game_object.transform)
    move_game_object_to_scene(game_object, None)
    frame.game_objects._remove_by_guid(game_object.guid)
    for component in game_object.components:
        del frame._components[component.guid]


def destroy_component(frame: Frame, component_id: ComponentIdentifier):
    component = find_component(frame, component_id)
    if component is None:
        return
    if isinstance(component, Transform):
        _detach(component)
    del frame._components[component.guid]
    component.game_object.components._remove_by_guid(component.guid)
