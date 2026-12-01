from __future__ import annotations

from abc import ABC

from plume.proxy.unity.component import Component


class Renderer(Component, ABC):
    """A renderer: its recorded fields (enabled, materials, local_bounds,
    lightmap_index...) are read from its RendererUpdate state."""
