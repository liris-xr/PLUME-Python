from plume.proxy.unity.component.component import Component


class GenericComponent(Component):
    """A component without a typed proxy: its recorded fields are read from
    its states."""
