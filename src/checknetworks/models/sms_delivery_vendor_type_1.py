from typing import Literal

SmsDeliveryVendorType1 = Literal['3cx', 'generic', 'yeastar']

SMS_DELIVERY_VENDOR_TYPE_1_VALUES: set[SmsDeliveryVendorType1] = { '3cx', 'generic', 'yeastar',  }

def check_sms_delivery_vendor_type_1(value: str) -> SmsDeliveryVendorType1:
    if value in SMS_DELIVERY_VENDOR_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_DELIVERY_VENDOR_TYPE_1_VALUES!r}")
