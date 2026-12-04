from typing import Literal

TransitOrderStatus = Literal['awaiting_approval', 'awaiting_connection', 'cancelled', 'completed', 'connected', 'exception', 'placed', 'staging', 'validating']

TRANSIT_ORDER_STATUS_VALUES: set[TransitOrderStatus] = { 'awaiting_approval', 'awaiting_connection', 'cancelled', 'completed', 'connected', 'exception', 'placed', 'staging', 'validating',  }

def check_transit_order_status(value: str) -> TransitOrderStatus:
    if value in TRANSIT_ORDER_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_ORDER_STATUS_VALUES!r}")
