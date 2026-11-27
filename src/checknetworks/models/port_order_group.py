from typing import Literal

PortOrderGroup = Literal['active', 'completed', 'rejected']

PORT_ORDER_GROUP_VALUES: set[PortOrderGroup] = { 'active', 'completed', 'rejected',  }

def check_port_order_group(value: str) -> PortOrderGroup:
    if value in PORT_ORDER_GROUP_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_ORDER_GROUP_VALUES!r}")
