from typing import Literal

ComplaintCauseType2Type1 = Literal['billing', 'connection', 'contract', 'credit', 'customer_service', 'fault', 'other', 'privacy']

COMPLAINT_CAUSE_TYPE_2_TYPE_1_VALUES: set[ComplaintCauseType2Type1] = { 'billing', 'connection', 'contract', 'credit', 'customer_service', 'fault', 'other', 'privacy',  }

def check_complaint_cause_type_2_type_1(value: str) -> ComplaintCauseType2Type1:
    if value in COMPLAINT_CAUSE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {COMPLAINT_CAUSE_TYPE_2_TYPE_1_VALUES!r}")
