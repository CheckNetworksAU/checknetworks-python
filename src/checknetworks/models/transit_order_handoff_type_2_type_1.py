from typing import Literal

TransitOrderHandoffType2Type1 = Literal['local', 'vll', 'xc']

TRANSIT_ORDER_HANDOFF_TYPE_2_TYPE_1_VALUES: set[TransitOrderHandoffType2Type1] = { 'local', 'vll', 'xc',  }

def check_transit_order_handoff_type_2_type_1(value: str) -> TransitOrderHandoffType2Type1:
    if value in TRANSIT_ORDER_HANDOFF_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_ORDER_HANDOFF_TYPE_2_TYPE_1_VALUES!r}")
