from typing import Literal

SmsChoiceInputType0MethodType3Type1 = Literal['email', 'teams', 'webhook']

SMS_CHOICE_INPUT_TYPE_0_METHOD_TYPE_3_TYPE_1_VALUES: set[SmsChoiceInputType0MethodType3Type1] = { 'email', 'teams', 'webhook',  }

def check_sms_choice_input_type_0_method_type_3_type_1(value: str) -> SmsChoiceInputType0MethodType3Type1:
    if value in SMS_CHOICE_INPUT_TYPE_0_METHOD_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_CHOICE_INPUT_TYPE_0_METHOD_TYPE_3_TYPE_1_VALUES!r}")
