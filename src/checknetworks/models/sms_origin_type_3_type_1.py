from typing import Literal

SmsOriginType3Type1 = Literal['api', 'entra_otp', 'portal', 'teams']

SMS_ORIGIN_TYPE_3_TYPE_1_VALUES: set[SmsOriginType3Type1] = { 'api', 'entra_otp', 'portal', 'teams',  }

def check_sms_origin_type_3_type_1(value: str) -> SmsOriginType3Type1:
    if value in SMS_ORIGIN_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_ORIGIN_TYPE_3_TYPE_1_VALUES!r}")
