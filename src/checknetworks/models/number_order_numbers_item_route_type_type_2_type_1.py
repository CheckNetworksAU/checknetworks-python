from typing import Literal

NumberOrderNumbersItemRouteTypeType2Type1 = Literal['ai_agent', 'application', 'disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk', 'voicemail']

NUMBER_ORDER_NUMBERS_ITEM_ROUTE_TYPE_TYPE_2_TYPE_1_VALUES: set[NumberOrderNumbersItemRouteTypeType2Type1] = { 'ai_agent', 'application', 'disconnected', 'fax2email', 'geographic', 'redirect', 'route_to_server', 'sip_address', 'time_of_day', 'trunk', 'voicemail',  }

def check_number_order_numbers_item_route_type_type_2_type_1(value: str) -> NumberOrderNumbersItemRouteTypeType2Type1:
    if value in NUMBER_ORDER_NUMBERS_ITEM_ROUTE_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ORDER_NUMBERS_ITEM_ROUTE_TYPE_TYPE_2_TYPE_1_VALUES!r}")
