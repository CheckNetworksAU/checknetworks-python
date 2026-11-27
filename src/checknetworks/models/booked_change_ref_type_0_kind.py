from typing import Literal

BookedChangeRefType0Kind = Literal['disconnect', 'planChange']

BOOKED_CHANGE_REF_TYPE_0_KIND_VALUES: set[BookedChangeRefType0Kind] = { 'disconnect', 'planChange',  }

def check_booked_change_ref_type_0_kind(value: str) -> BookedChangeRefType0Kind:
    if value in BOOKED_CHANGE_REF_TYPE_0_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOOKED_CHANGE_REF_TYPE_0_KIND_VALUES!r}")
