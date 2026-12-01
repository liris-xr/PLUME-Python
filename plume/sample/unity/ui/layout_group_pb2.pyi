from plume.sample.unity import identifiers_pb2 as _identifiers_pb2
from plume.sample.unity.ui import text_pb2 as _text_pb2
from plume.sample.common import vector2_pb2 as _vector2_pb2
from plume.sample.common import vector4_pb2 as _vector4_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GridCorner(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GRID_CORNER_UPPER_LEFT: _ClassVar[GridCorner]
    GRID_CORNER_UPPER_RIGHT: _ClassVar[GridCorner]
    GRID_CORNER_LOWER_LEFT: _ClassVar[GridCorner]
    GRID_CORNER_LOWER_RIGHT: _ClassVar[GridCorner]

class GridAxis(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GRID_AXIS_HORIZONTAL: _ClassVar[GridAxis]
    GRID_AXIS_VERTICAL: _ClassVar[GridAxis]

class GridConstraint(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GRID_CONSTRAINT_FLEXIBLE: _ClassVar[GridConstraint]
    GRID_CONSTRAINT_FIXED_COLUMN_COUNT: _ClassVar[GridConstraint]
    GRID_CONSTRAINT_FIXED_ROW_COUNT: _ClassVar[GridConstraint]

class AspectMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ASPECT_MODE_NONE: _ClassVar[AspectMode]
    ASPECT_MODE_WIDTH_CONTROLS_HEIGHT: _ClassVar[AspectMode]
    ASPECT_MODE_HEIGHT_CONTROLS_WIDTH: _ClassVar[AspectMode]
    ASPECT_MODE_FIT_IN_PARENT: _ClassVar[AspectMode]
    ASPECT_MODE_ENVELOPE_PARENT: _ClassVar[AspectMode]
GRID_CORNER_UPPER_LEFT: GridCorner
GRID_CORNER_UPPER_RIGHT: GridCorner
GRID_CORNER_LOWER_LEFT: GridCorner
GRID_CORNER_LOWER_RIGHT: GridCorner
GRID_AXIS_HORIZONTAL: GridAxis
GRID_AXIS_VERTICAL: GridAxis
GRID_CONSTRAINT_FLEXIBLE: GridConstraint
GRID_CONSTRAINT_FIXED_COLUMN_COUNT: GridConstraint
GRID_CONSTRAINT_FIXED_ROW_COUNT: GridConstraint
ASPECT_MODE_NONE: AspectMode
ASPECT_MODE_WIDTH_CONTROLS_HEIGHT: AspectMode
ASPECT_MODE_HEIGHT_CONTROLS_WIDTH: AspectMode
ASPECT_MODE_FIT_IN_PARENT: AspectMode
ASPECT_MODE_ENVELOPE_PARENT: AspectMode

class HorizontalOrVerticalLayoutGroupCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class HorizontalOrVerticalLayoutGroupDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class HorizontalOrVerticalLayoutGroupUpdate(_message.Message):
    __slots__ = ("component", "enabled", "vertical", "padding", "child_alignment", "spacing", "child_control_width", "child_control_height", "child_force_expand_width", "child_force_expand_height", "child_scale_width", "child_scale_height", "reverse_arrangement")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_FIELD_NUMBER: _ClassVar[int]
    PADDING_FIELD_NUMBER: _ClassVar[int]
    CHILD_ALIGNMENT_FIELD_NUMBER: _ClassVar[int]
    SPACING_FIELD_NUMBER: _ClassVar[int]
    CHILD_CONTROL_WIDTH_FIELD_NUMBER: _ClassVar[int]
    CHILD_CONTROL_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    CHILD_FORCE_EXPAND_WIDTH_FIELD_NUMBER: _ClassVar[int]
    CHILD_FORCE_EXPAND_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    CHILD_SCALE_WIDTH_FIELD_NUMBER: _ClassVar[int]
    CHILD_SCALE_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    REVERSE_ARRANGEMENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    vertical: bool
    padding: _vector4_pb2.Vector4
    child_alignment: _text_pb2.TextAnchor
    spacing: float
    child_control_width: bool
    child_control_height: bool
    child_force_expand_width: bool
    child_force_expand_height: bool
    child_scale_width: bool
    child_scale_height: bool
    reverse_arrangement: bool
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., vertical: bool = ..., padding: _Optional[_Union[_vector4_pb2.Vector4, _Mapping]] = ..., child_alignment: _Optional[_Union[_text_pb2.TextAnchor, str]] = ..., spacing: _Optional[float] = ..., child_control_width: bool = ..., child_control_height: bool = ..., child_force_expand_width: bool = ..., child_force_expand_height: bool = ..., child_scale_width: bool = ..., child_scale_height: bool = ..., reverse_arrangement: bool = ...) -> None: ...

class GridLayoutGroupCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class GridLayoutGroupDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class GridLayoutGroupUpdate(_message.Message):
    __slots__ = ("component", "enabled", "padding", "child_alignment", "cell_size", "spacing", "start_corner", "start_axis", "constraint", "constraint_count")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    PADDING_FIELD_NUMBER: _ClassVar[int]
    CHILD_ALIGNMENT_FIELD_NUMBER: _ClassVar[int]
    CELL_SIZE_FIELD_NUMBER: _ClassVar[int]
    SPACING_FIELD_NUMBER: _ClassVar[int]
    START_CORNER_FIELD_NUMBER: _ClassVar[int]
    START_AXIS_FIELD_NUMBER: _ClassVar[int]
    CONSTRAINT_FIELD_NUMBER: _ClassVar[int]
    CONSTRAINT_COUNT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    padding: _vector4_pb2.Vector4
    child_alignment: _text_pb2.TextAnchor
    cell_size: _vector2_pb2.Vector2
    spacing: _vector2_pb2.Vector2
    start_corner: GridCorner
    start_axis: GridAxis
    constraint: GridConstraint
    constraint_count: int
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., padding: _Optional[_Union[_vector4_pb2.Vector4, _Mapping]] = ..., child_alignment: _Optional[_Union[_text_pb2.TextAnchor, str]] = ..., cell_size: _Optional[_Union[_vector2_pb2.Vector2, _Mapping]] = ..., spacing: _Optional[_Union[_vector2_pb2.Vector2, _Mapping]] = ..., start_corner: _Optional[_Union[GridCorner, str]] = ..., start_axis: _Optional[_Union[GridAxis, str]] = ..., constraint: _Optional[_Union[GridConstraint, str]] = ..., constraint_count: _Optional[int] = ...) -> None: ...

class LayoutElementCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class LayoutElementDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class LayoutElementUpdate(_message.Message):
    __slots__ = ("component", "enabled", "ignore_layout", "min_width", "min_height", "preferred_width", "preferred_height", "flexible_width", "flexible_height", "layout_priority")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    IGNORE_LAYOUT_FIELD_NUMBER: _ClassVar[int]
    MIN_WIDTH_FIELD_NUMBER: _ClassVar[int]
    MIN_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    PREFERRED_WIDTH_FIELD_NUMBER: _ClassVar[int]
    PREFERRED_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    FLEXIBLE_WIDTH_FIELD_NUMBER: _ClassVar[int]
    FLEXIBLE_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    LAYOUT_PRIORITY_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    ignore_layout: bool
    min_width: float
    min_height: float
    preferred_width: float
    preferred_height: float
    flexible_width: float
    flexible_height: float
    layout_priority: int
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., ignore_layout: bool = ..., min_width: _Optional[float] = ..., min_height: _Optional[float] = ..., preferred_width: _Optional[float] = ..., preferred_height: _Optional[float] = ..., flexible_width: _Optional[float] = ..., flexible_height: _Optional[float] = ..., layout_priority: _Optional[int] = ...) -> None: ...

class AspectRatioFitterCreate(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class AspectRatioFitterDestroy(_message.Message):
    __slots__ = ("component",)
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ...) -> None: ...

class AspectRatioFitterUpdate(_message.Message):
    __slots__ = ("component", "enabled", "aspect_mode", "aspect_ratio")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    ASPECT_MODE_FIELD_NUMBER: _ClassVar[int]
    ASPECT_RATIO_FIELD_NUMBER: _ClassVar[int]
    component: _identifiers_pb2.ComponentIdentifier
    enabled: bool
    aspect_mode: AspectMode
    aspect_ratio: float
    def __init__(self, component: _Optional[_Union[_identifiers_pb2.ComponentIdentifier, _Mapping]] = ..., enabled: bool = ..., aspect_mode: _Optional[_Union[AspectMode, str]] = ..., aspect_ratio: _Optional[float] = ...) -> None: ...
