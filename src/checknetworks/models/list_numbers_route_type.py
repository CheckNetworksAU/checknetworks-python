from typing import Literal

ListNumbersRouteType = Literal['ai_agent', 'application', 'disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk', 'voicemail']

LIST_NUMBERS_ROUTE_TYPE_VALUES: set[ListNumbersRouteType] = { 'ai_agent', 'application', 'disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk', 'voicemail',  }

def check_list_numbers_route_type(value: str) -> ListNumbersRouteType:
    if value in LIST_NUMBERS_ROUTE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_NUMBERS_ROUTE_TYPE_VALUES!r}")
