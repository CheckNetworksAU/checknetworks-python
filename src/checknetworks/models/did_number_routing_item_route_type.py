from typing import Literal

DidNumberRoutingItemRouteType = Literal['disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk', 'voicemail']

DID_NUMBER_ROUTING_ITEM_ROUTE_TYPE_VALUES: set[DidNumberRoutingItemRouteType] = { 'disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk', 'voicemail',  }

def check_did_number_routing_item_route_type(value: str) -> DidNumberRoutingItemRouteType:
    if value in DID_NUMBER_ROUTING_ITEM_ROUTE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DID_NUMBER_ROUTING_ITEM_ROUTE_TYPE_VALUES!r}")
