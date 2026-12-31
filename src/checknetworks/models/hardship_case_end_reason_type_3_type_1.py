from typing import Literal

HardshipCaseEndReasonType3Type1 = Literal['completed', 'customer_request', 'not_kept', 'recorded_in_error']

HARDSHIP_CASE_END_REASON_TYPE_3_TYPE_1_VALUES: set[HardshipCaseEndReasonType3Type1] = { 'completed', 'customer_request', 'not_kept', 'recorded_in_error',  }

def check_hardship_case_end_reason_type_3_type_1(value: str) -> HardshipCaseEndReasonType3Type1:
    if value in HARDSHIP_CASE_END_REASON_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_CASE_END_REASON_TYPE_3_TYPE_1_VALUES!r}")
