from __future__ import annotations

import functools
from typing import TYPE_CHECKING, List, Optional, Union
from uuid import UUID

import numpy as np

from plume.proxy.common.quaternion import (
    Quaternion,
    quaternion_products,
    rotation_matrices,
)
from plume.proxy.common.vector3 import Vector3
from plume.proxy.unity.component.component import Component

if TYPE_CHECKING:
    from plume.proxy.unity.game_object import GameObject


class Transform(Component):
    _parent: Optional[Transform]
    _children: List[Transform]
    _local_position: Vector3
    _local_rotation: Quaternion
    _local_scale: Vector3

    def __init__(self, guid: Union[str, UUID], game_object: GameObject):
        super().__init__(guid, game_object)
        self._parent = None
        self._children = []
        self._local_position = Vector3(0, 0, 0)
        self._local_rotation = Quaternion(0, 0, 0, 1)
        self._local_scale = Vector3(1, 1, 1)

    def _invalidate_cached_world_matrix(self):
        # A cached matrix caches those of its parents: without one, no
        # descendant has one.
        if self.__dict__.pop("world_matrix", None) is None:
            return
        for child in self._children:
            child._invalidate_cached_world_matrix()

    @functools.cached_property
    def world_matrix(self) -> np.ndarray:
        """The (4, 4) matrix from the local space to the world space."""
        [local] = trs_matrices(
            np.array([self._local_position]),
            np.array([self._local_rotation]),
            np.array([self._local_scale]),
        )
        if self._parent is None:
            return local
        return self._parent.world_matrix @ local

    @property
    def world_position(self) -> Vector3:
        return Vector3(*self.world_matrix[:3, 3])

    @property
    def world_rotation(self) -> Quaternion:
        """As in Unity, the product of the local rotations of the transform
        and its ancestors, whatever their scales."""
        rotation = self._local_rotation.numpy()[None]
        parent = self._parent
        while parent is not None:
            rotation = quaternion_products(
                parent._local_rotation.numpy()[None], rotation
            )
            parent = parent._parent
        return Quaternion(*map(float, rotation[0]))

    @property
    def world_scale(self) -> Vector3:
        return Vector3(*np.linalg.norm(self.world_matrix[:3, :3], axis=0))

    @property
    def parent(self) -> Optional[Transform]:
        return self._parent

    @property
    def children(self) -> List[Transform]:
        return self._children.copy()

    @property
    def sibling_index(self) -> int:
        """The index among its parent's children, or its scene's roots."""
        siblings = self._siblings()
        return siblings.index(self) if self in siblings else 0

    def _siblings(self) -> List[Transform]:
        """Its parent's children, or its scene's roots; a new empty list if
        it has neither."""
        if self._parent is not None:
            return self._parent._children
        scene = self.game_object.scene
        return scene._roots if scene is not None else []

    @property
    def local_position(self) -> Vector3:
        return self._local_position

    @property
    def local_rotation(self) -> Quaternion:
        return self._local_rotation

    @property
    def local_scale(self) -> Vector3:
        return self._local_scale

    def __repr__(self):
        return (
            f"Transform(guid={self.guid}, sibling_index={self.sibling_index}, "
            f"local_position={self._local_position}, "
            f"local_rotation={self._local_rotation}, "
            f"local_scale={self._local_scale})"
        )


def trs_matrices(
    position: np.ndarray, rotation: np.ndarray, scale: np.ndarray
) -> np.ndarray:
    """Returns the matrices of local transforms.

    Args:
        position: (N, 3) translations.
        rotation: (N, 4) rotations, as x y z w quaternions.
        scale: (N, 3) scales.

    Returns:
        (N, 4, 4) matrices scaling, then rotating, then translating a point.
    """
    matrices = np.zeros((len(position), 4, 4))
    matrices[:, :3, :3] = (
        rotation_matrices(rotation) * np.asarray(scale)[:, np.newaxis, :]
    )
    matrices[:, :3, 3] = position
    matrices[:, 3, 3] = 1
    return matrices
