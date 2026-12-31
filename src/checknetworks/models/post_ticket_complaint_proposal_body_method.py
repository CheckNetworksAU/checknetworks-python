from typing import Literal

PostTicketComplaintProposalBodyMethod = Literal['email', 'in_person', 'phone', 'portal', 'post', 'sms']

POST_TICKET_COMPLAINT_PROPOSAL_BODY_METHOD_VALUES: set[PostTicketComplaintProposalBodyMethod] = { 'email', 'in_person', 'phone', 'portal', 'post', 'sms',  }

def check_post_ticket_complaint_proposal_body_method(value: str) -> PostTicketComplaintProposalBodyMethod:
    if value in POST_TICKET_COMPLAINT_PROPOSAL_BODY_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_TICKET_COMPLAINT_PROPOSAL_BODY_METHOD_VALUES!r}")
