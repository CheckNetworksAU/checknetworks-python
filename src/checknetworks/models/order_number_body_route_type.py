from typing import Literal

OrderNumberBodyRouteType = Literal['redirect', 'sip_address', 'trunk']

ORDER_NUMBER_BODY_ROUTE_TYPE_VALUES: set[OrderNumberBodyRouteType] = { 'redirect', 'sip_address', 'trunk',  }

def check_order_number_body_route_type(value: str) -> OrderNumberBodyRouteType:
    if value in ORDER_NUMBER_BODY_ROUTE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_NUMBER_BODY_ROUTE_TYPE_VALUES!r}")
