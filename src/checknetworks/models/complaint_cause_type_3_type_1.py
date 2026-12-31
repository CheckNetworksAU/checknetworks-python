from typing import Literal

ComplaintCauseType3Type1 = Literal['billing', 'connection', 'contract', 'credit', 'customer_service', 'fault', 'other', 'privacy']

COMPLAINT_CAUSE_TYPE_3_TYPE_1_VALUES: set[ComplaintCauseType3Type1] = { 'billing', 'connection', 'contract', 'credit', 'customer_service', 'fault', 'other', 'privacy',  }

def check_complaint_cause_type_3_type_1(value: str) -> ComplaintCauseType3Type1:
    if value in COMPLAINT_CAUSE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {COMPLAINT_CAUSE_TYPE_3_TYPE_1_VALUES!r}")
