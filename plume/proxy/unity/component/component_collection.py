from typing import TypeVar

from plume.proxy.collection import GuidCollection
from plume.proxy.unity.component.component import Component

TC = TypeVar("TC", bound=Component)


class ComponentCollection(GuidCollection[TC]):
    pass
