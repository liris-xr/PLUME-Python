from __future__ import annotations
from dataclasses import dataclass, field

from uuid import UUID

from plume.proxy.state import HasState


@dataclass(frozen=True)
class Asset(HasState):
    """An asset referenced by the record. A runtime asset (material, mesh,
    volume profile) also has the states recorded for it."""

    guid: UUID
    asset_bundle_path: str
    _states: dict = field(
        init=False, default_factory=dict, compare=False, repr=False
    )
