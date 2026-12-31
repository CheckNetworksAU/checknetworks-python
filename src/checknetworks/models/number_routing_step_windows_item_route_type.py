from typing import Literal

NumberRoutingStepWindowsItemRouteType = Literal['ai_agent', 'application', 'disconnected', 'fax2email', 'redirect', 'route_to_server', 'sip_address', 'trunk', 'voicemail']

NUMBER_ROUTING_STEP_WINDOWS_ITEM_ROUTE_TYPE_VALUES: set[NumberRoutingStepWindowsItemRouteType] = { 'ai_agent', 'application', 'disconnected', 'fax2email', 'redirect', 'route_to_server', 'sip_address', 'trunk', 'voicemail',  }

def check_number_routing_step_windows_item_route_type(value: str) -> NumberRoutingStepWindowsItemRouteType:
    if value in NUMBER_ROUTING_STEP_WINDOWS_ITEM_ROUTE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_WINDOWS_ITEM_ROUTE_TYPE_VALUES!r}")
