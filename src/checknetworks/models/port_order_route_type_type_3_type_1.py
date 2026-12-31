from typing import Literal

PortOrderRouteTypeType3Type1 = Literal['disconnected', 'hosted_pbx', 'redirect', 'sip_address', 'trunk']

PORT_ORDER_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES: set[PortOrderRouteTypeType3Type1] = { 'disconnected', 'hosted_pbx', 'redirect', 'sip_address', 'trunk',  }

def check_port_order_route_type_type_3_type_1(value: str) -> PortOrderRouteTypeType3Type1:
    if value in PORT_ORDER_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_ORDER_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES!r}")
