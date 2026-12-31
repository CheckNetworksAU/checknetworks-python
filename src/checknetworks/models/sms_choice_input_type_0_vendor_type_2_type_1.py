from typing import Literal

SmsChoiceInputType0VendorType2Type1 = Literal['3cx', 'generic', 'yeastar']

SMS_CHOICE_INPUT_TYPE_0_VENDOR_TYPE_2_TYPE_1_VALUES: set[SmsChoiceInputType0VendorType2Type1] = { '3cx', 'generic', 'yeastar',  }

def check_sms_choice_input_type_0_vendor_type_2_type_1(value: str) -> SmsChoiceInputType0VendorType2Type1:
    if value in SMS_CHOICE_INPUT_TYPE_0_VENDOR_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_CHOICE_INPUT_TYPE_0_VENDOR_TYPE_2_TYPE_1_VALUES!r}")
