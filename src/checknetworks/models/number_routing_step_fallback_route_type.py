from typing import Literal

NumberRoutingStepFallbackRouteType = Literal['disconnected', 'fax2email', 'redirect', 'route_to_server', 'sip_address', 'trunk']

NUMBER_ROUTING_STEP_FALLBACK_ROUTE_TYPE_VALUES: set[NumberRoutingStepFallbackRouteType] = { 'disconnected', 'fax2email', 'redirect', 'route_to_server', 'sip_address', 'trunk',  }

def check_number_routing_step_fallback_route_type(value: str) -> NumberRoutingStepFallbackRouteType:
    if value in NUMBER_ROUTING_STEP_FALLBACK_ROUTE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_FALLBACK_ROUTE_TYPE_VALUES!r}")
