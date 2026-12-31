from typing import Literal

HardshipCaseEndReasonType2Type1 = Literal['completed', 'customer_request', 'not_kept', 'recorded_in_error']

HARDSHIP_CASE_END_REASON_TYPE_2_TYPE_1_VALUES: set[HardshipCaseEndReasonType2Type1] = { 'completed', 'customer_request', 'not_kept', 'recorded_in_error',  }

def check_hardship_case_end_reason_type_2_type_1(value: str) -> HardshipCaseEndReasonType2Type1:
    if value in HARDSHIP_CASE_END_REASON_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_CASE_END_REASON_TYPE_2_TYPE_1_VALUES!r}")
