from typing import Literal

OpenEndUserHardshipBodyAcceptedMethodType3Type1 = Literal['email', 'in_person', 'phone', 'post', 'sms']

OPEN_END_USER_HARDSHIP_BODY_ACCEPTED_METHOD_TYPE_3_TYPE_1_VALUES: set[OpenEndUserHardshipBodyAcceptedMethodType3Type1] = { 'email', 'in_person', 'phone', 'post', 'sms',  }

def check_open_end_user_hardship_body_accepted_method_type_3_type_1(value: str) -> OpenEndUserHardshipBodyAcceptedMethodType3Type1:
    if value in OPEN_END_USER_HARDSHIP_BODY_ACCEPTED_METHOD_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPEN_END_USER_HARDSHIP_BODY_ACCEPTED_METHOD_TYPE_3_TYPE_1_VALUES!r}")
