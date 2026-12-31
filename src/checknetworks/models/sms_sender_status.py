from typing import Literal

SmsSenderStatus = Literal['approved', 'awaiting_code', 'blocked', 'pending', 'rejected', 'revoked', 'withdrawn']

SMS_SENDER_STATUS_VALUES: set[SmsSenderStatus] = { 'approved', 'awaiting_code', 'blocked', 'pending', 'rejected', 'revoked', 'withdrawn',  }

def check_sms_sender_status(value: str) -> SmsSenderStatus:
    if value in SMS_SENDER_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_SENDER_STATUS_VALUES!r}")
