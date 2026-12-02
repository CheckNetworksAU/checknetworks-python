from typing import Literal

CreateTransitOrderBodyMode = Literal['bgp', 'static']

CREATE_TRANSIT_ORDER_BODY_MODE_VALUES: set[CreateTransitOrderBodyMode] = { 'bgp', 'static',  }

def check_create_transit_order_body_mode(value: str) -> CreateTransitOrderBodyMode:
    if value in CREATE_TRANSIT_ORDER_BODY_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_TRANSIT_ORDER_BODY_MODE_VALUES!r}")
