from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Vector2:
    x: float = 0.0
    y: float = 0.0

    def numpy(self) -> np.ndarray:
        return np.array([self.x, self.y], dtype=np.float32)

    def __array__(self) -> np.ndarray:
        return self.numpy()
