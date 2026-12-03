"""Classification and merging of the frame samples without a typed decoder.

A component, a runtime asset or the frame keeps the latest state of each kind
of update it receives: the merge of every update received so far.
"""

from __future__ import annotations

import enum
import functools
from typing import Callable, Hashable, Optional

from google.protobuf.descriptor import Descriptor, FieldDescriptor
from google.protobuf.message import Message

from plume.decoder.declarations import IDENTIFIER_NAMES


class Kind(enum.Enum):
    COMPONENT_CREATE = enum.auto()
    COMPONENT_DESTROY = enum.auto()
    COMPONENT_UPDATE = enum.auto()
    COMPONENT_EVENT = enum.auto()
    ASSET_CREATE = enum.auto()
    ASSET_DESTROY = enum.auto()
    ASSET_UPDATE = enum.auto()
    GLOBAL = enum.auto()
    # Identifies a game object or a scene, or refers to data: needs a typed
    # decoder.
    OTHER = enum.auto()


# Full snapshots, replacing the previous state.
_SNAPSHOTS = ("MeshUpdate", "LightmapsUpdate", "RendererPropertyBlockUpdate")

# Updates of one item among several, kept per item: the key of the item.
_ITEM_KEYS = {
    "RendererPropertyBlockUpdate": "material_index",
    "VolumeComponentUpdate": "type",
}

# Repeated fields holding only the changed items, merged by key.
_KEYED_ITEMS: dict[tuple[str, str], Callable[[Message], Hashable]] = {
    ("AnimatorUpdate", "parameters"): lambda p: p.name,
    ("AnimatorUpdate", "layers"): lambda layer: layer.layer,
    # A texture records its value and its scale and offset under one name.
    ("MaterialUpdate", "properties"): lambda p: (
        p.name,
        p.WhichOneof("value"),
    ),
    ("VisualEffectUpdate", "properties"): lambda p: p.name,
    ("VolumeComponentUpdate", "parameters"): lambda p: p.name,
}


@functools.cache
def classify(descriptor: Descriptor) -> Kind:
    """Returns the kind of a frame sample, from its name and fields."""
    name = descriptor.name
    component = descriptor.fields_by_name.get("component")
    if _is_identifier(component, "ComponentIdentifier"):
        if name.endswith("Create"):
            return Kind.COMPONENT_CREATE
        if name.endswith("Destroy"):
            return Kind.COMPONENT_DESTROY
        if "Update" in name:
            return Kind.COMPONENT_UPDATE
        return Kind.COMPONENT_EVENT

    if name == "AssetDataReference":
        return Kind.OTHER

    first = descriptor.fields[0] if descriptor.fields else None
    if _is_identifier(first, "AssetIdentifier"):
        # Settings also start with an asset (e.g. the skybox) but are global.
        if "Settings" in name:
            return Kind.GLOBAL
        if name.endswith("Create"):
            return Kind.ASSET_CREATE
        if name.endswith("Destroy"):
            return Kind.ASSET_DESTROY
        return Kind.ASSET_UPDATE

    if any(_is_identifier(first, type_name) for type_name in IDENTIFIER_NAMES):
        return Kind.OTHER
    return Kind.GLOBAL


def _is_identifier(field: Optional[FieldDescriptor], type_name: str) -> bool:
    return (
        field is not None
        and field.message_type is not None
        and field.message_type.name == type_name
    )


def type_name_of(descriptor: Descriptor) -> str:
    """Returns the name of the recorded type, e.g. "Light" for LightCreate."""
    name = descriptor.name
    for suffix in ("Create", "Destroy", "Update"):
        if name.endswith(suffix):
            return name[: -len(suffix)]
    return name


def state_key(message: Message) -> Hashable:
    """Returns the key of the state that the message updates."""
    item_key = _ITEM_KEYS.get(message.DESCRIPTOR.name)
    if item_key is None:
        return type(message)
    return type(message), getattr(message, item_key)


def merge(state: Optional[Message], update: Message) -> Message:
    """Returns the state updated with the fields set in the update.

    Unset fields keep their value, repeated fields are replaced (even by an
    empty list) unless they list only changed items, which are merged by key.
    The arguments are left unmodified.
    """
    merged = type(update)()
    if state is None or update.DESCRIPTOR.name in _SNAPSHOTS:
        merged.CopyFrom(update)
        if state is not None:
            _keep_unchanged(merged, state)
    else:
        merged.CopyFrom(state)
        _merge_into(merged, update)
    return merged


def _keep_unchanged(snapshot: Message, state: Message) -> None:
    """Takes from the state the fields a snapshot leaves out as unchanged
    (e.g. a mesh update holding only what changed)."""
    if "unchanged_fields" not in snapshot.DESCRIPTOR.fields_by_name:
        return
    for number in snapshot.unchanged_fields:
        field = snapshot.DESCRIPTOR.fields_by_number[number]
        if field.label == FieldDescriptor.LABEL_REPEATED:
            getattr(snapshot, field.name).extend(getattr(state, field.name))
        elif state.HasField(field.name):
            getattr(snapshot, field.name).CopyFrom(getattr(state, field.name))
    snapshot.ClearField("unchanged_fields")


def _merge_into(target: Message, update: Message) -> None:
    descriptor = update.DESCRIPTOR

    if descriptor.name == "AnimatorUpdate" and update.HasField("controller"):
        # A new controller records all its parameters and layers again.
        target.ClearField("parameters")
        target.ClearField("layers")

    for field in descriptor.fields:
        name = field.name
        if descriptor.name == "MaterialUpdate" and name.endswith("_keywords"):
            continue
        if field.label == FieldDescriptor.LABEL_REPEATED:
            key = _KEYED_ITEMS.get((descriptor.name, name))
            if key is None:
                target.ClearField(name)
                getattr(target, name).extend(getattr(update, name))
            else:
                _upsert(getattr(target, name), getattr(update, name), key)
        elif field.has_presence and not update.HasField(name):
            continue
        elif field.message_type is None:
            setattr(target, name, getattr(update, name))
        elif _is_partial(field.message_type):
            _merge_into(getattr(target, name), getattr(update, name))
        else:
            getattr(target, name).CopyFrom(getattr(update, name))

    if descriptor.name == "MaterialUpdate":
        disabled = set(update.disabled_keywords)
        enabled = [k for k in target.enabled_keywords if k not in disabled]
        enabled += [k for k in update.enabled_keywords if k not in enabled]
        target.ClearField("enabled_keywords")
        target.enabled_keywords.extend(enabled)


def _upsert(target, items, key: Callable[[Message], Hashable]) -> None:
    indices = {key(item): i for i, item in enumerate(target)}
    for item in items:
        index = indices.get(key(item))
        if index is None:
            indices[key(item)] = len(target)
            target.add().CopyFrom(item)
        else:
            target[index].CopyFrom(item)


@functools.cache
def _is_partial(descriptor: Descriptor) -> bool:
    """Whether a message records only its changed fields."""
    return all(field.has_presence for field in descriptor.fields)
