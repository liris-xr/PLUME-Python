from __future__ import annotations

from typing import (
    TYPE_CHECKING,
    Optional,
)
from uuid import UUID

from plume.proxy.unity.component import Component, ComponentCollection
from plume.proxy.unity.component.transform import Transform

if TYPE_CHECKING:
    from plume.proxy.unity.scene import Scene


class GameObject:
    _guid: UUID
    _scene: Scene

    _name: str
    _active: bool
    _tag: str
    _layer: int
    _components: ComponentCollection

    def __init__(self, guid: UUID):
        self._guid = guid
        self._scene = None
        self._name = "GameObject"
        self._active = True
        self._tag = ""
        self._layer = 0
        self._components = ComponentCollection()

    @property
    def guid(self) -> UUID:
        return self._guid

    @property
    def scene(self) -> Optional[Scene]:
        """The scene of the game object, None until recorded."""
        return self._scene

    @property
    def name(self) -> str:
        return self._name

    @property
    def active(self) -> bool:
        return self._active

    @property
    def tag(self) -> str:
        return self._tag

    @property
    def layer(self) -> int:
        return self._layer

    @property
    def path(self) -> str:
        """Its path in the hierarchy, e.g. "XR Origin/Camera Offset/Main
        Camera"."""
        names = [self._name]
        parent = self.transform.parent if self.transform else None
        while parent is not None:
            names.append(parent.game_object.name)
            parent = parent.parent
        return "/".join(reversed(names))

    @property
    def transform(self) -> Optional[Transform]:
        return next(
            (c for c in self._components if isinstance(c, Transform)), None
        )

    @property
    def components(self) -> ComponentCollection[Component]:
        return self._components

    def component(self, type_name: str) -> Optional[Component]:
        """Returns its first component recorded with a type, e.g. "Light", or
        None."""
        return next(
            (c for c in self._components if type_name in c.type_names), None
        )

    def __hash__(self):
        return hash(self._guid)

    def __eq__(self, other):
        if not isinstance(other, GameObject):
            return False
        return self._guid == other._guid

    def __str__(self):
        scene_name = self._scene.name if self._scene else None
        return (
            f'"{self._name}" (guid={self._guid}, scene="{scene_name}", '
            f"components={self._components})"
        )

    def __repr__(self):
        return (
            f"GameObject(guid={self._guid}, scene={self._scene}, "
            f'name="{self._name}", active={self._active}, tag="{self._tag}", '
            f"layer={self._layer}, components={self._components})"
        )
