from typing import Literal

GetOrderFeasibilityFromPortId = Literal['1', '2', '3', '4']

GET_ORDER_FEASIBILITY_FROM_PORT_ID_VALUES: set[GetOrderFeasibilityFromPortId] = { '1', '2', '3', '4',  }

def check_get_order_feasibility_from_port_id(value: str) -> GetOrderFeasibilityFromPortId:
    if value in GET_ORDER_FEASIBILITY_FROM_PORT_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ORDER_FEASIBILITY_FROM_PORT_ID_VALUES!r}")
