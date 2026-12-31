from typing import Literal

UpdateNumberBodyRouteType = Literal['ai_agent', 'application', 'disconnected', 'fax2email', 'redirect', 'sip_address', 'trunk', 'voicemail']

UPDATE_NUMBER_BODY_ROUTE_TYPE_VALUES: set[UpdateNumberBodyRouteType] = { 'ai_agent', 'application', 'disconnected', 'fax2email', 'redirect', 'sip_address', 'trunk', 'voicemail',  }

def check_update_number_body_route_type(value: str) -> UpdateNumberBodyRouteType:
    if value in UPDATE_NUMBER_BODY_ROUTE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_NUMBER_BODY_ROUTE_TYPE_VALUES!r}")
