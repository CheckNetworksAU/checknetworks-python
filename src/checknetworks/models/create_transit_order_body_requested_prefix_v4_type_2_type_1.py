from typing import Literal

CreateTransitOrderBodyRequestedPrefixV4Type2Type1 = Literal['/28', '/29', '/31']

CREATE_TRANSIT_ORDER_BODY_REQUESTED_PREFIX_V4_TYPE_2_TYPE_1_VALUES: set[CreateTransitOrderBodyRequestedPrefixV4Type2Type1] = { '/28', '/29', '/31',  }

def check_create_transit_order_body_requested_prefix_v4_type_2_type_1(value: str) -> CreateTransitOrderBodyRequestedPrefixV4Type2Type1:
    if value in CREATE_TRANSIT_ORDER_BODY_REQUESTED_PREFIX_V4_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_TRANSIT_ORDER_BODY_REQUESTED_PREFIX_V4_TYPE_2_TYPE_1_VALUES!r}")
