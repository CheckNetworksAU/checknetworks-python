from typing import Literal

NumberOrderNumbersItemRouteTypeType3Type1 = Literal['ai_agent', 'application', 'disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk', 'voicemail']

NUMBER_ORDER_NUMBERS_ITEM_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES: set[NumberOrderNumbersItemRouteTypeType3Type1] = { 'ai_agent', 'application', 'disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk', 'voicemail',  }

def check_number_order_numbers_item_route_type_type_3_type_1(value: str) -> NumberOrderNumbersItemRouteTypeType3Type1:
    if value in NUMBER_ORDER_NUMBERS_ITEM_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ORDER_NUMBERS_ITEM_ROUTE_TYPE_TYPE_3_TYPE_1_VALUES!r}")
