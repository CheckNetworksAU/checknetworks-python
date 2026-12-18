from typing import Literal

SmsDeliveryMethodType1 = Literal['email', 'teams', 'webhook']

SMS_DELIVERY_METHOD_TYPE_1_VALUES: set[SmsDeliveryMethodType1] = { 'email', 'teams', 'webhook',  }

def check_sms_delivery_method_type_1(value: str) -> SmsDeliveryMethodType1:
    if value in SMS_DELIVERY_METHOD_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_DELIVERY_METHOD_TYPE_1_VALUES!r}")
