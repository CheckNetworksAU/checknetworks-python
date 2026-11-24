from typing import Literal

PortOrderDirection = Literal['in', 'out']

PORT_ORDER_DIRECTION_VALUES: set[PortOrderDirection] = { 'in', 'out',  }

def check_port_order_direction(value: str) -> PortOrderDirection:
    if value in PORT_ORDER_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_ORDER_DIRECTION_VALUES!r}")
