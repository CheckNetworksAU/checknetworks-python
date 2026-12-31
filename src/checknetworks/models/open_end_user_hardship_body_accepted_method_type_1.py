from typing import Literal

OpenEndUserHardshipBodyAcceptedMethodType1 = Literal['email', 'in_person', 'phone', 'post', 'sms']

OPEN_END_USER_HARDSHIP_BODY_ACCEPTED_METHOD_TYPE_1_VALUES: set[OpenEndUserHardshipBodyAcceptedMethodType1] = { 'email', 'in_person', 'phone', 'post', 'sms',  }

def check_open_end_user_hardship_body_accepted_method_type_1(value: str) -> OpenEndUserHardshipBodyAcceptedMethodType1:
    if value in OPEN_END_USER_HARDSHIP_BODY_ACCEPTED_METHOD_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPEN_END_USER_HARDSHIP_BODY_ACCEPTED_METHOD_TYPE_1_VALUES!r}")
