from typing import Literal

ListPortsGroup = Literal['active', 'completed', 'rejected']

LIST_PORTS_GROUP_VALUES: set[ListPortsGroup] = { 'active', 'completed', 'rejected',  }

def check_list_ports_group(value: str) -> ListPortsGroup:
    if value in LIST_PORTS_GROUP_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PORTS_GROUP_VALUES!r}")
