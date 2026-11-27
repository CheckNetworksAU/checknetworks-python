from typing import Literal

PatchTicketBodyComplaintOutcome = Literal['resolved', 'unresolved', 'withdrawn']

PATCH_TICKET_BODY_COMPLAINT_OUTCOME_VALUES: set[PatchTicketBodyComplaintOutcome] = { 'resolved', 'unresolved', 'withdrawn',  }

def check_patch_ticket_body_complaint_outcome(value: str) -> PatchTicketBodyComplaintOutcome:
    if value in PATCH_TICKET_BODY_COMPLAINT_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_TICKET_BODY_COMPLAINT_OUTCOME_VALUES!r}")
