from typing import Literal

OpenEndUserHardshipBodyContactPreferenceType2Type1 = Literal['email', 'phone', 'sms']

OPEN_END_USER_HARDSHIP_BODY_CONTACT_PREFERENCE_TYPE_2_TYPE_1_VALUES: set[OpenEndUserHardshipBodyContactPreferenceType2Type1] = { 'email', 'phone', 'sms',  }

def check_open_end_user_hardship_body_contact_preference_type_2_type_1(value: str) -> OpenEndUserHardshipBodyContactPreferenceType2Type1:
    if value in OPEN_END_USER_HARDSHIP_BODY_CONTACT_PREFERENCE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPEN_END_USER_HARDSHIP_BODY_CONTACT_PREFERENCE_TYPE_2_TYPE_1_VALUES!r}")
