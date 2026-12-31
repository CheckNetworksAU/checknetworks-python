from typing import Literal

TicketComplaintType0AssessmentType2Type1 = Literal['escalated', 'prioritised', 'unchanged']

TICKET_COMPLAINT_TYPE_0_ASSESSMENT_TYPE_2_TYPE_1_VALUES: set[TicketComplaintType0AssessmentType2Type1] = { 'escalated', 'prioritised', 'unchanged',  }

def check_ticket_complaint_type_0_assessment_type_2_type_1(value: str) -> TicketComplaintType0AssessmentType2Type1:
    if value in TICKET_COMPLAINT_TYPE_0_ASSESSMENT_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_COMPLAINT_TYPE_0_ASSESSMENT_TYPE_2_TYPE_1_VALUES!r}")
