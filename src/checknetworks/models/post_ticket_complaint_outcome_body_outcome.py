from typing import Literal

PostTicketComplaintOutcomeBodyOutcome = Literal['closed_no_further_action', 'resolved', 'unresolved', 'withdrawn']

POST_TICKET_COMPLAINT_OUTCOME_BODY_OUTCOME_VALUES: set[PostTicketComplaintOutcomeBodyOutcome] = { 'closed_no_further_action', 'resolved', 'unresolved', 'withdrawn',  }

def check_post_ticket_complaint_outcome_body_outcome(value: str) -> PostTicketComplaintOutcomeBodyOutcome:
    if value in POST_TICKET_COMPLAINT_OUTCOME_BODY_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_TICKET_COMPLAINT_OUTCOME_BODY_OUTCOME_VALUES!r}")
