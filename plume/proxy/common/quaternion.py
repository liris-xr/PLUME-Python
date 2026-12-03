from __future__ import annotations

from dataclasses import dataclass
from math import sqrt

import numpy as np

from plume.proxy.common.vector3 import Vector3


@dataclass(frozen=True)
class Quaternion:
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0
    w: float = 1.0

    def numpy(self) -> np.ndarray:
        return np.array([self.x, self.y, self.z, self.w], dtype=np.float32)

    def __array__(self) -> np.ndarray:
        return self.numpy()

    @staticmethod
    def from_matrix(matrix: np.ndarray) -> Quaternion:
        if matrix.shape != (3, 3):
            raise ValueError(f"Invalid rotation matrix shape {matrix.shape}")

        m00, m01, m02 = matrix[0]
        m10, m11, m12 = matrix[1]
        m20, m21, m22 = matrix[2]

        q_abs = np.sqrt(
            np.maximum(
                0,
                np.array(
                    [
                        1.0 + m00 + m11 + m22,
                        1.0 + m00 - m11 - m22,
                        1.0 - m00 + m11 - m22,
                        1.0 - m00 - m11 + m22,
                    ]
                ),
            )
        )

        quat_by_rijk = np.array(
            [
                [q_abs[0] ** 2, m21 - m12, m02 - m20, m10 - m01],
                [m21 - m12, q_abs[1] ** 2, m10 + m01, m02 + m20],
                [m02 - m20, m10 + m01, q_abs[2] ** 2, m12 + m21],
                [m10 - m01, m20 + m02, m21 + m12, q_abs[3] ** 2],
            ]
        )

        flr = 0.1
        q_abs_max = np.maximum(q_abs[:, None], flr)
        quat_candidates = quat_by_rijk / (2.0 * q_abs_max)

        max_idx = q_abs.argmax()
        out = quat_candidates[max_idx]

        norm = np.linalg.norm(out)
        if out[0] < 0:
            out = -out
        out = out / norm

        return Quaternion(out[1], out[2], out[3], out[0])

    def normalize(self) -> Quaternion:
        norm = sqrt(self.x**2 + self.y**2 + self.z**2 + self.w**2)
        return Quaternion(
            self.x / norm, self.y / norm, self.z / norm, self.w / norm
        )

    def to_euler(self) -> Vector3:
        """Returns the roll, pitch and yaw, in radians about x, y and z, of
        the rotation Rz(yaw) Ry(pitch) Rx(roll): not Unity's eulerAngles,
        in degrees and in ZXY order."""
        q0, q1, q2, q3 = self.w, self.x, self.y, self.z
        roll = np.arctan2(
            2 * (q0 * q1 + q2 * q3), q0**2 - q1**2 - q2**2 + q3**2
        )
        pitch = np.arcsin(2 * (q0 * q2 - q3 * q1))
        yaw = np.arctan2(
            2 * (q0 * q3 + q1 * q2), q0**2 + q1**2 - q2**2 - q3**2
        )
        return Vector3(roll, pitch, yaw)

    def as_matrix(self) -> np.ndarray:
        return rotation_matrices(np.array([self]))[0]


def rotation_matrices(quaternions: np.ndarray) -> np.ndarray:
    """Returns the (N, 3, 3) rotation matrices of (N, 4) x y z w quaternions."""
    x, y, z, w = np.asarray(quaternions, dtype=np.float64).T
    return np.stack(
        [
            w * w + x * x - y * y - z * z,
            2 * (x * y - w * z),
            2 * (x * z + w * y),
            2 * (x * y + w * z),
            w * w - x * x + y * y - z * z,
            2 * (y * z - w * x),
            2 * (x * z - w * y),
            2 * (y * z + w * x),
            w * w - x * x - y * y + z * z,
        ],
        axis=-1,
    ).reshape(-1, 3, 3)


def quaternion_products(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Returns the (N, 4) products a * b of (N, 4) x y z w quaternions: the
    rotation b, then a."""
    ax, ay, az, aw = np.asarray(a, dtype=np.float64).T
    bx, by, bz, bw = np.asarray(b, dtype=np.float64).T
    return np.stack(
        [
            aw * bx + ax * bw + ay * bz - az * by,
            aw * by - ax * bz + ay * bw + az * bx,
            aw * bz + ax * by - ay * bx + az * bw,
            aw * bw - ax * bx - ay * by - az * bz,
        ],
        axis=-1,
    )
