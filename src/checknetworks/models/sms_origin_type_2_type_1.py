from typing import Literal

SmsOriginType2Type1 = Literal['api', 'entra_otp', 'portal', 'teams']

SMS_ORIGIN_TYPE_2_TYPE_1_VALUES: set[SmsOriginType2Type1] = { 'api', 'entra_otp', 'portal', 'teams',  }

def check_sms_origin_type_2_type_1(value: str) -> SmsOriginType2Type1:
    if value in SMS_ORIGIN_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_ORIGIN_TYPE_2_TYPE_1_VALUES!r}")
