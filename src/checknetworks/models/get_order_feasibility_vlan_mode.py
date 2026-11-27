from typing import Literal

GetOrderFeasibilityVlanMode = Literal['Default-Mapped', 'Tagged']

GET_ORDER_FEASIBILITY_VLAN_MODE_VALUES: set[GetOrderFeasibilityVlanMode] = { 'Default-Mapped', 'Tagged',  }

def check_get_order_feasibility_vlan_mode(value: str) -> GetOrderFeasibilityVlanMode:
    if value in GET_ORDER_FEASIBILITY_VLAN_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ORDER_FEASIBILITY_VLAN_MODE_VALUES!r}")
