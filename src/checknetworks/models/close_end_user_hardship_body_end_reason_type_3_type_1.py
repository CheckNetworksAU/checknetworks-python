from typing import Literal

CloseEndUserHardshipBodyEndReasonType3Type1 = Literal['customer_request', 'not_kept', 'recorded_in_error']

CLOSE_END_USER_HARDSHIP_BODY_END_REASON_TYPE_3_TYPE_1_VALUES: set[CloseEndUserHardshipBodyEndReasonType3Type1] = { 'customer_request', 'not_kept', 'recorded_in_error',  }

def check_close_end_user_hardship_body_end_reason_type_3_type_1(value: str) -> CloseEndUserHardshipBodyEndReasonType3Type1:
    if value in CLOSE_END_USER_HARDSHIP_BODY_END_REASON_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CLOSE_END_USER_HARDSHIP_BODY_END_REASON_TYPE_3_TYPE_1_VALUES!r}")
