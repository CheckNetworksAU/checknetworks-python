from typing import Literal

ListSmsStatus = Literal['delivered', 'failed', 'pending']

LIST_SMS_STATUS_VALUES: set[ListSmsStatus] = { 'delivered', 'failed', 'pending',  }

def check_list_sms_status(value: str) -> ListSmsStatus:
    if value in LIST_SMS_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_SMS_STATUS_VALUES!r}")
