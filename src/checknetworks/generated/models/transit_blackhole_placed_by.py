from typing import Literal

TransitBlackholePlacedBy = Literal['customer', 'staff']

TRANSIT_BLACKHOLE_PLACED_BY_VALUES: set[TransitBlackholePlacedBy] = { 'customer', 'staff',  }

def check_transit_blackhole_placed_by(value: str) -> TransitBlackholePlacedBy:
    if value in TRANSIT_BLACKHOLE_PLACED_BY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_BLACKHOLE_PLACED_BY_VALUES!r}")
