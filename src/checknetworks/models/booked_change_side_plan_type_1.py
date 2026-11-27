from typing import Literal

BookedChangeSidePlanType1 = Literal['payg', 'ultimate']

BOOKED_CHANGE_SIDE_PLAN_TYPE_1_VALUES: set[BookedChangeSidePlanType1] = { 'payg', 'ultimate',  }

def check_booked_change_side_plan_type_1(value: str) -> BookedChangeSidePlanType1:
    if value in BOOKED_CHANGE_SIDE_PLAN_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOOKED_CHANGE_SIDE_PLAN_TYPE_1_VALUES!r}")
