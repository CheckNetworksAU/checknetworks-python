from typing import Literal

SmsDeliveryMethodType3Type1 = Literal['email', 'teams', 'webhook']

SMS_DELIVERY_METHOD_TYPE_3_TYPE_1_VALUES: set[SmsDeliveryMethodType3Type1] = { 'email', 'teams', 'webhook',  }

def check_sms_delivery_method_type_3_type_1(value: str) -> SmsDeliveryMethodType3Type1:
    if value in SMS_DELIVERY_METHOD_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_DELIVERY_METHOD_TYPE_3_TYPE_1_VALUES!r}")
