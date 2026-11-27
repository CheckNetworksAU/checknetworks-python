from typing import Literal

SmsDeliveryVendorType3Type1 = Literal['3cx', 'generic', 'yeastar']

SMS_DELIVERY_VENDOR_TYPE_3_TYPE_1_VALUES: set[SmsDeliveryVendorType3Type1] = { '3cx', 'generic', 'yeastar',  }

def check_sms_delivery_vendor_type_3_type_1(value: str) -> SmsDeliveryVendorType3Type1:
    if value in SMS_DELIVERY_VENDOR_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_DELIVERY_VENDOR_TYPE_3_TYPE_1_VALUES!r}")
