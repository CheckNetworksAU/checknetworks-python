from typing import Literal

NumberRoutingStepRulesItemRouteType = Literal['disconnected', 'fax2email', 'redirect', 'route_to_server', 'sip_address', 'trunk']

NUMBER_ROUTING_STEP_RULES_ITEM_ROUTE_TYPE_VALUES: set[NumberRoutingStepRulesItemRouteType] = { 'disconnected', 'fax2email', 'redirect', 'route_to_server', 'sip_address', 'trunk',  }

def check_number_routing_step_rules_item_route_type(value: str) -> NumberRoutingStepRulesItemRouteType:
    if value in NUMBER_ROUTING_STEP_RULES_ITEM_ROUTE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ROUTING_STEP_RULES_ITEM_ROUTE_TYPE_VALUES!r}")
