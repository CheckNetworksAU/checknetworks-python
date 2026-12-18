from typing import Literal

UpdateOtpIntegrationBodySenderKind = Literal['alpha', 'number', 'shared']

UPDATE_OTP_INTEGRATION_BODY_SENDER_KIND_VALUES: set[UpdateOtpIntegrationBodySenderKind] = { 'alpha', 'number', 'shared',  }

def check_update_otp_integration_body_sender_kind(value: str) -> UpdateOtpIntegrationBodySenderKind:
    if value in UPDATE_OTP_INTEGRATION_BODY_SENDER_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_OTP_INTEGRATION_BODY_SENDER_KIND_VALUES!r}")
