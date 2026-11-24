from typing import Literal

SmsMessageStatus = Literal['delivered', 'failed', 'pending']

SMS_MESSAGE_STATUS_VALUES: set[SmsMessageStatus] = { 'delivered', 'failed', 'pending',  }

def check_sms_message_status(value: str) -> SmsMessageStatus:
    if value in SMS_MESSAGE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_MESSAGE_STATUS_VALUES!r}")
