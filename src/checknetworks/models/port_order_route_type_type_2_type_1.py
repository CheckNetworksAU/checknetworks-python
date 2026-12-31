from typing import Literal

PortOrderRouteTypeType2Type1 = Literal['disconnected', 'hosted_pbx', 'redirect', 'sip_address', 'trunk']

PORT_ORDER_ROUTE_TYPE_TYPE_2_TYPE_1_VALUES: set[PortOrderRouteTypeType2Type1] = { 'disconnected', 'hosted_pbx', 'redirect', 'sip_address', 'trunk',  }

def check_port_order_route_type_type_2_type_1(value: str) -> PortOrderRouteTypeType2Type1:
    if value in PORT_ORDER_ROUTE_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_ORDER_ROUTE_TYPE_TYPE_2_TYPE_1_VALUES!r}")
