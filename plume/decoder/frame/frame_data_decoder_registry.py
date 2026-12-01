from __future__ import annotations

import importlib
import pkgutil
from typing import TypeVar, Dict, Type, Callable
from google.protobuf.message import Message

from plume.decoder.frame.frame_data_decoder import FrameDataDecoder

T = TypeVar("T", bound=Message)
_frame_data_decoder_registry: Dict[Type[T], FrameDataDecoder[T]] = {}


def register_frame_data_decoder(
    type: Type[T],
) -> Callable[[Type[FrameDataDecoder[T]]], Type[FrameDataDecoder[T]]]:
    def decorator(cls: Type[FrameDataDecoder[T]]) -> Type[FrameDataDecoder[T]]:
        _frame_data_decoder_registry[type] = cls()
        return cls

    return decorator


def get_frame_data_decoder(type: Type[T]):
    cls = _frame_data_decoder_registry.get(type)
    if cls is None:
        raise KeyError(f"No decoder found for {type}")
    return cls


def _register_all_frame_data_decoders():
    package = importlib.import_module("plume.decoder.frame")
    for module in pkgutil.walk_packages(
        package.__path__, package.__name__ + "."
    ):
        importlib.import_module(module.name)


_register_all_frame_data_decoders()
