from typing import Literal

PostTicketOutageComplaintBodyDetermination = Literal['natural_disaster_exempt', 'network_outage_complaint', 'ordinary_complaint']

POST_TICKET_OUTAGE_COMPLAINT_BODY_DETERMINATION_VALUES: set[PostTicketOutageComplaintBodyDetermination] = { 'natural_disaster_exempt', 'network_outage_complaint', 'ordinary_complaint',  }

def check_post_ticket_outage_complaint_body_determination(value: str) -> PostTicketOutageComplaintBodyDetermination:
    if value in POST_TICKET_OUTAGE_COMPLAINT_BODY_DETERMINATION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_TICKET_OUTAGE_COMPLAINT_BODY_DETERMINATION_VALUES!r}")
