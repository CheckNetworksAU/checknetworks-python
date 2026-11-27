from typing import Literal

TicketComplaintType0OutcomeType3Type1 = Literal['closed_no_further_action', 'resolved', 'unresolved', 'withdrawn']

TICKET_COMPLAINT_TYPE_0_OUTCOME_TYPE_3_TYPE_1_VALUES: set[TicketComplaintType0OutcomeType3Type1] = { 'closed_no_further_action', 'resolved', 'unresolved', 'withdrawn',  }

def check_ticket_complaint_type_0_outcome_type_3_type_1(value: str) -> TicketComplaintType0OutcomeType3Type1:
    if value in TICKET_COMPLAINT_TYPE_0_OUTCOME_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_COMPLAINT_TYPE_0_OUTCOME_TYPE_3_TYPE_1_VALUES!r}")
