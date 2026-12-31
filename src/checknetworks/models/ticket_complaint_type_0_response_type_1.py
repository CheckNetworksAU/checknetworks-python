from typing import Literal

TicketComplaintType0ResponseType1 = Literal['accepted', 'rejected']

TICKET_COMPLAINT_TYPE_0_RESPONSE_TYPE_1_VALUES: set[TicketComplaintType0ResponseType1] = { 'accepted', 'rejected',  }

def check_ticket_complaint_type_0_response_type_1(value: str) -> TicketComplaintType0ResponseType1:
    if value in TICKET_COMPLAINT_TYPE_0_RESPONSE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_COMPLAINT_TYPE_0_RESPONSE_TYPE_1_VALUES!r}")
