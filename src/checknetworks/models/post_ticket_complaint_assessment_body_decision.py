from typing import Literal

PostTicketComplaintAssessmentBodyDecision = Literal['escalated', 'prioritised', 'unchanged']

POST_TICKET_COMPLAINT_ASSESSMENT_BODY_DECISION_VALUES: set[PostTicketComplaintAssessmentBodyDecision] = { 'escalated', 'prioritised', 'unchanged',  }

def check_post_ticket_complaint_assessment_body_decision(value: str) -> PostTicketComplaintAssessmentBodyDecision:
    if value in POST_TICKET_COMPLAINT_ASSESSMENT_BODY_DECISION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_TICKET_COMPLAINT_ASSESSMENT_BODY_DECISION_VALUES!r}")
