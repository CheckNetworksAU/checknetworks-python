from typing import Literal

GetOrderFeasibilityTransferType = Literal['Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal']

GET_ORDER_FEASIBILITY_TRANSFER_TYPE_VALUES: set[GetOrderFeasibilityTransferType] = { 'Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal',  }

def check_get_order_feasibility_transfer_type(value: str) -> GetOrderFeasibilityTransferType:
    if value in GET_ORDER_FEASIBILITY_TRANSFER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ORDER_FEASIBILITY_TRANSFER_TYPE_VALUES!r}")
