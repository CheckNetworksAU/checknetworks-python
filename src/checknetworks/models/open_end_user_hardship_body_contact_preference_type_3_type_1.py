from typing import Literal

OpenEndUserHardshipBodyContactPreferenceType3Type1 = Literal['email', 'phone', 'sms']

OPEN_END_USER_HARDSHIP_BODY_CONTACT_PREFERENCE_TYPE_3_TYPE_1_VALUES: set[OpenEndUserHardshipBodyContactPreferenceType3Type1] = { 'email', 'phone', 'sms',  }

def check_open_end_user_hardship_body_contact_preference_type_3_type_1(value: str) -> OpenEndUserHardshipBodyContactPreferenceType3Type1:
    if value in OPEN_END_USER_HARDSHIP_BODY_CONTACT_PREFERENCE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPEN_END_USER_HARDSHIP_BODY_CONTACT_PREFERENCE_TYPE_3_TYPE_1_VALUES!r}")
