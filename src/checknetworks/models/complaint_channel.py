from typing import Literal

ComplaintChannel = Literal['email', 'in_store', 'live_chat', 'online_form', 'other', 'phone', 'post']

COMPLAINT_CHANNEL_VALUES: set[ComplaintChannel] = { 'email', 'in_store', 'live_chat', 'online_form', 'other', 'phone', 'post',  }

def check_complaint_channel(value: str) -> ComplaintChannel:
    if value in COMPLAINT_CHANNEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {COMPLAINT_CHANNEL_VALUES!r}")
