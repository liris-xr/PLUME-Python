from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SelectionState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SELECTION_STATE_NORMAL: _ClassVar[SelectionState]
    SELECTION_STATE_HIGHLIGHTED: _ClassVar[SelectionState]
    SELECTION_STATE_PRESSED: _ClassVar[SelectionState]
    SELECTION_STATE_SELECTED: _ClassVar[SelectionState]
    SELECTION_STATE_DISABLED: _ClassVar[SelectionState]

class SelectableTransition(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SELECTABLE_TRANSITION_NONE: _ClassVar[SelectableTransition]
    SELECTABLE_TRANSITION_COLOR_TINT: _ClassVar[SelectableTransition]
    SELECTABLE_TRANSITION_SPRITE_SWAP: _ClassVar[SelectableTransition]
    SELECTABLE_TRANSITION_ANIMATION: _ClassVar[SelectableTransition]
SELECTION_STATE_NORMAL: SelectionState
SELECTION_STATE_HIGHLIGHTED: SelectionState
SELECTION_STATE_PRESSED: SelectionState
SELECTION_STATE_SELECTED: SelectionState
SELECTION_STATE_DISABLED: SelectionState
SELECTABLE_TRANSITION_NONE: SelectableTransition
SELECTABLE_TRANSITION_COLOR_TINT: SelectableTransition
SELECTABLE_TRANSITION_SPRITE_SWAP: SelectableTransition
SELECTABLE_TRANSITION_ANIMATION: SelectableTransition

class SelectableCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class SelectableDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class SelectableUpdate(_message.Message):
    __slots__ = ("component", "enabled", "interactable", "selection_state", "transition", "target_graphic")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    INTERACTABLE_FIELD_NUMBER: _ClassVar[int]
    SELECTION_STATE_FIELD_NUMBER: _ClassVar[int]
    TRANSITION_FIELD_NUMBER: _ClassVar[int]
    TARGET_GRAPHIC_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    interactable: bool
    selection_state: SelectionState
    transition: SelectableTransition
    target_graphic: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., interactable: bool = ..., selection_state: _Optional[_Union[SelectionState, str]] = ..., transition: _Optional[_Union[SelectableTransition, str]] = ..., target_graphic: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...
