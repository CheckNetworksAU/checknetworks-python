from typing import Literal

ListPortsDirection = Literal['in', 'out']

LIST_PORTS_DIRECTION_VALUES: set[ListPortsDirection] = { 'in', 'out',  }

def check_list_ports_direction(value: str) -> ListPortsDirection:
    if value in LIST_PORTS_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PORTS_DIRECTION_VALUES!r}")
