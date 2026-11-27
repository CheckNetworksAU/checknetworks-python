from typing import Literal

GetOrderFeasibilityUnidPortId = Literal['1', '2', '3', '4']

GET_ORDER_FEASIBILITY_UNID_PORT_ID_VALUES: set[GetOrderFeasibilityUnidPortId] = { '1', '2', '3', '4',  }

def check_get_order_feasibility_unid_port_id(value: str) -> GetOrderFeasibilityUnidPortId:
    if value in GET_ORDER_FEASIBILITY_UNID_PORT_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ORDER_FEASIBILITY_UNID_PORT_ID_VALUES!r}")
