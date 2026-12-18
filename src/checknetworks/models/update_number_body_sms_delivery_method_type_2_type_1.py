from typing import Literal

UpdateNumberBodySmsDeliveryMethodType2Type1 = Literal['email', 'teams', 'webhook']

UPDATE_NUMBER_BODY_SMS_DELIVERY_METHOD_TYPE_2_TYPE_1_VALUES: set[UpdateNumberBodySmsDeliveryMethodType2Type1] = { 'email', 'teams', 'webhook',  }

def check_update_number_body_sms_delivery_method_type_2_type_1(value: str) -> UpdateNumberBodySmsDeliveryMethodType2Type1:
    if value in UPDATE_NUMBER_BODY_SMS_DELIVERY_METHOD_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_NUMBER_BODY_SMS_DELIVERY_METHOD_TYPE_2_TYPE_1_VALUES!r}")
