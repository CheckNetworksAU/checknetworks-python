from typing import Literal

BookedChangeSidePlanType3Type1 = Literal['payg', 'ultimate']

BOOKED_CHANGE_SIDE_PLAN_TYPE_3_TYPE_1_VALUES: set[BookedChangeSidePlanType3Type1] = { 'payg', 'ultimate',  }

def check_booked_change_side_plan_type_3_type_1(value: str) -> BookedChangeSidePlanType3Type1:
    if value in BOOKED_CHANGE_SIDE_PLAN_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOOKED_CHANGE_SIDE_PLAN_TYPE_3_TYPE_1_VALUES!r}")
