from typing import Literal

SendOtpBodyChannel = Literal['sms', 'voice']

SEND_OTP_BODY_CHANNEL_VALUES: set[SendOtpBodyChannel] = { 'sms', 'voice',  }

def check_send_otp_body_channel(value: str) -> SendOtpBodyChannel:
    if value in SEND_OTP_BODY_CHANNEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SEND_OTP_BODY_CHANNEL_VALUES!r}")
