from typing import Literal

TransitOrderHandoff = Literal['local', 'vll', 'xc']

TRANSIT_ORDER_HANDOFF_VALUES: set[TransitOrderHandoff] = { 'local', 'vll', 'xc',  }

def check_transit_order_handoff(value: str) -> TransitOrderHandoff:
    if value in TRANSIT_ORDER_HANDOFF_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_ORDER_HANDOFF_VALUES!r}")
