from typing import Literal

PostTicketComplaintResponseBodyResponse = Literal['accepted', 'rejected']

POST_TICKET_COMPLAINT_RESPONSE_BODY_RESPONSE_VALUES: set[PostTicketComplaintResponseBodyResponse] = { 'accepted', 'rejected',  }

def check_post_ticket_complaint_response_body_response(value: str) -> PostTicketComplaintResponseBodyResponse:
    if value in POST_TICKET_COMPLAINT_RESPONSE_BODY_RESPONSE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_TICKET_COMPLAINT_RESPONSE_BODY_RESPONSE_VALUES!r}")
