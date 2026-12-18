from typing import Literal

CreateOtpIntegrationBodySenderKindType2Type1 = Literal['alpha', 'number', 'shared']

CREATE_OTP_INTEGRATION_BODY_SENDER_KIND_TYPE_2_TYPE_1_VALUES: set[CreateOtpIntegrationBodySenderKindType2Type1] = { 'alpha', 'number', 'shared',  }

def check_create_otp_integration_body_sender_kind_type_2_type_1(value: str) -> CreateOtpIntegrationBodySenderKindType2Type1:
    if value in CREATE_OTP_INTEGRATION_BODY_SENDER_KIND_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_OTP_INTEGRATION_BODY_SENDER_KIND_TYPE_2_TYPE_1_VALUES!r}")
