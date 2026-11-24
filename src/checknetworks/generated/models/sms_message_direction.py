from typing import Literal

SmsMessageDirection = Literal['inbound', 'outbound']

SMS_MESSAGE_DIRECTION_VALUES: set[SmsMessageDirection] = { 'inbound', 'outbound',  }

def check_sms_message_direction(value: str) -> SmsMessageDirection:
    if value in SMS_MESSAGE_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_MESSAGE_DIRECTION_VALUES!r}")
