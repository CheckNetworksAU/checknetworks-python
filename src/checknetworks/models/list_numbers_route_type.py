from typing import Literal

ListNumbersRouteType = Literal['disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk']

LIST_NUMBERS_ROUTE_TYPE_VALUES: set[ListNumbersRouteType] = { 'disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk',  }

def check_list_numbers_route_type(value: str) -> ListNumbersRouteType:
    if value in LIST_NUMBERS_ROUTE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_NUMBERS_ROUTE_TYPE_VALUES!r}")
