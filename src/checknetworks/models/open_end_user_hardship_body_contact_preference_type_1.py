from typing import Literal

OpenEndUserHardshipBodyContactPreferenceType1 = Literal['email', 'phone', 'sms']

OPEN_END_USER_HARDSHIP_BODY_CONTACT_PREFERENCE_TYPE_1_VALUES: set[OpenEndUserHardshipBodyContactPreferenceType1] = { 'email', 'phone', 'sms',  }

def check_open_end_user_hardship_body_contact_preference_type_1(value: str) -> OpenEndUserHardshipBodyContactPreferenceType1:
    if value in OPEN_END_USER_HARDSHIP_BODY_CONTACT_PREFERENCE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPEN_END_USER_HARDSHIP_BODY_CONTACT_PREFERENCE_TYPE_1_VALUES!r}")
