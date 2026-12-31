from typing import Literal

PortInRequestRouteTypeType3Type1 = Literal['disconnected', 'redirect', 'sip_address', 'trunk']

PORT_IN_REQUEST_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES: set[PortInRequestRouteTypeType3Type1] = { 'disconnected', 'redirect', 'sip_address', 'trunk',  }

def check_port_in_request_route_type_type_3_type_1(value: str) -> PortInRequestRouteTypeType3Type1:
    if value in PORT_IN_REQUEST_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_IN_REQUEST_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES!r}")
