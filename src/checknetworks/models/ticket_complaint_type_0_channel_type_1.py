from typing import Literal

TicketComplaintType0ChannelType1 = Literal['email', 'in_store', 'live_chat', 'online_form', 'other', 'phone', 'post']

TICKET_COMPLAINT_TYPE_0_CHANNEL_TYPE_1_VALUES: set[TicketComplaintType0ChannelType1] = { 'email', 'in_store', 'live_chat', 'online_form', 'other', 'phone', 'post',  }

def check_ticket_complaint_type_0_channel_type_1(value: str) -> TicketComplaintType0ChannelType1:
    if value in TICKET_COMPLAINT_TYPE_0_CHANNEL_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_COMPLAINT_TYPE_0_CHANNEL_TYPE_1_VALUES!r}")
