from typing import Literal

UpdatePortBodyRouteTypeType3Type1 = Literal['disconnected', 'redirect', 'sip_address', 'trunk']

UPDATE_PORT_BODY_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES: set[UpdatePortBodyRouteTypeType3Type1] = { 'disconnected', 'redirect', 'sip_address', 'trunk',  }

def check_update_port_body_route_type_type_3_type_1(value: str) -> UpdatePortBodyRouteTypeType3Type1:
    if value in UPDATE_PORT_BODY_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_PORT_BODY_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES!r}")
