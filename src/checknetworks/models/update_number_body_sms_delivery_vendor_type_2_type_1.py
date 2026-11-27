from typing import Literal

UpdateNumberBodySmsDeliveryVendorType2Type1 = Literal['3cx', 'generic', 'yeastar']

UPDATE_NUMBER_BODY_SMS_DELIVERY_VENDOR_TYPE_2_TYPE_1_VALUES: set[UpdateNumberBodySmsDeliveryVendorType2Type1] = { '3cx', 'generic', 'yeastar',  }

def check_update_number_body_sms_delivery_vendor_type_2_type_1(value: str) -> UpdateNumberBodySmsDeliveryVendorType2Type1:
    if value in UPDATE_NUMBER_BODY_SMS_DELIVERY_VENDOR_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_NUMBER_BODY_SMS_DELIVERY_VENDOR_TYPE_2_TYPE_1_VALUES!r}")
