from typing import Literal

PostTicketOutageComplaintNoticeBodyMethod = Literal['email', 'portal', 'post', 'sms']

POST_TICKET_OUTAGE_COMPLAINT_NOTICE_BODY_METHOD_VALUES: set[PostTicketOutageComplaintNoticeBodyMethod] = { 'email', 'portal', 'post', 'sms',  }

def check_post_ticket_outage_complaint_notice_body_method(value: str) -> PostTicketOutageComplaintNoticeBodyMethod:
    if value in POST_TICKET_OUTAGE_COMPLAINT_NOTICE_BODY_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_TICKET_OUTAGE_COMPLAINT_NOTICE_BODY_METHOD_VALUES!r}")
