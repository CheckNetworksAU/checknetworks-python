from typing import Literal

SmsDeliveryInputVendorType1 = Literal['3cx', 'generic', 'yeastar']

SMS_DELIVERY_INPUT_VENDOR_TYPE_1_VALUES: set[SmsDeliveryInputVendorType1] = { '3cx', 'generic', 'yeastar',  }

def check_sms_delivery_input_vendor_type_1(value: str) -> SmsDeliveryInputVendorType1:
    if value in SMS_DELIVERY_INPUT_VENDOR_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_DELIVERY_INPUT_VENDOR_TYPE_1_VALUES!r}")
