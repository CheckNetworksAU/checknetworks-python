from typing import Literal

TransitOrderPlacedVia = Literal['api', 'staff', 'wholesale']

TRANSIT_ORDER_PLACED_VIA_VALUES: set[TransitOrderPlacedVia] = { 'api', 'staff', 'wholesale',  }

def check_transit_order_placed_via(value: str) -> TransitOrderPlacedVia:
    if value in TRANSIT_ORDER_PLACED_VIA_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_ORDER_PLACED_VIA_VALUES!r}")
