from typing import Literal

TransitOrderHandoffType3Type1 = Literal['local', 'vll', 'xc']

TRANSIT_ORDER_HANDOFF_TYPE_3_TYPE_1_VALUES: set[TransitOrderHandoffType3Type1] = { 'local', 'vll', 'xc',  }

def check_transit_order_handoff_type_3_type_1(value: str) -> TransitOrderHandoffType3Type1:
    if value in TRANSIT_ORDER_HANDOFF_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_ORDER_HANDOFF_TYPE_3_TYPE_1_VALUES!r}")
