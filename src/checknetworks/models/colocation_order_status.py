from typing import Literal

ColocationOrderStatus = Literal['cancelled', 'fulfilled', 'submitted']

COLOCATION_ORDER_STATUS_VALUES: set[ColocationOrderStatus] = { 'cancelled', 'fulfilled', 'submitted',  }

def check_colocation_order_status(value: str) -> ColocationOrderStatus:
    if value in COLOCATION_ORDER_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {COLOCATION_ORDER_STATUS_VALUES!r}")
