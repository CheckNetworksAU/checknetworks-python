from typing import Literal

DidNumberRouteTypeType3Type1 = Literal['ai_agent', 'application', 'disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk', 'voicemail']

DID_NUMBER_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES: set[DidNumberRouteTypeType3Type1] = { 'ai_agent', 'application', 'disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk', 'voicemail',  }

def check_did_number_route_type_type_3_type_1(value: str) -> DidNumberRouteTypeType3Type1:
    if value in DID_NUMBER_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DID_NUMBER_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES!r}")
