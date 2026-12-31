from typing import Literal

NumberRoutingStepRouteType = Literal['ai_agent', 'application', 'disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk', 'voicemail']

NUMBER_ROUTING_STEP_ROUTE_TYPE_VALUES: set[NumberRoutingStepRouteType] = { 'ai_agent', 'application', 'disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk', 'voicemail',  }

def check_number_routing_step_route_type(value: str) -> NumberRoutingStepRouteType:
    if value in NUMBER_ROUTING_STEP_ROUTE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_ROUTE_TYPE_VALUES!r}")
