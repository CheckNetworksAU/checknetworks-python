from typing import Literal

NumberOrderStatus = Literal['cancelled', 'completed', 'draft', 'failed', 'pending']

NUMBER_ORDER_STATUS_VALUES: set[NumberOrderStatus] = { 'cancelled', 'completed', 'draft', 'failed', 'pending',  }

def check_number_order_status(value: str) -> NumberOrderStatus:
    if value in NUMBER_ORDER_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ORDER_STATUS_VALUES!r}")
