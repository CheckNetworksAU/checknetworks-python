from typing import Literal

NumberOrderRouteType = Literal['disconnected', 'redirect', 'sip_address', 'trunk']

NUMBER_ORDER_ROUTE_TYPE_VALUES: set[NumberOrderRouteType] = { 'disconnected', 'redirect', 'sip_address', 'trunk',  }

def check_number_order_route_type(value: str) -> NumberOrderRouteType:
    if value in NUMBER_ORDER_ROUTE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ORDER_ROUTE_TYPE_VALUES!r}")
