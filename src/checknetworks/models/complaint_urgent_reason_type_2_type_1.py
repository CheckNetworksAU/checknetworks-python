from typing import Literal

ComplaintUrgentReasonType2Type1 = Literal['disconnection_no_due_process', 'hardship_disconnection', 'priority_assistance', 'safety_threat']

COMPLAINT_URGENT_REASON_TYPE_2_TYPE_1_VALUES: set[ComplaintUrgentReasonType2Type1] = { 'disconnection_no_due_process', 'hardship_disconnection', 'priority_assistance', 'safety_threat',  }

def check_complaint_urgent_reason_type_2_type_1(value: str) -> ComplaintUrgentReasonType2Type1:
    if value in COMPLAINT_URGENT_REASON_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {COMPLAINT_URGENT_REASON_TYPE_2_TYPE_1_VALUES!r}")
