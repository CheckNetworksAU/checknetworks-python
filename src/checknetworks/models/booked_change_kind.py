from typing import Literal

BookedChangeKind = Literal['disconnect', 'planChange']

BOOKED_CHANGE_KIND_VALUES: set[BookedChangeKind] = { 'disconnect', 'planChange',  }

def check_booked_change_kind(value: str) -> BookedChangeKind:
    if value in BOOKED_CHANGE_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOOKED_CHANGE_KIND_VALUES!r}")
