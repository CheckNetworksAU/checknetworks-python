from typing import Literal

HardshipCaseContactPreferenceType3Type1 = Literal['email', 'phone', 'sms']

HARDSHIP_CASE_CONTACT_PREFERENCE_TYPE_3_TYPE_1_VALUES: set[HardshipCaseContactPreferenceType3Type1] = { 'email', 'phone', 'sms',  }

def check_hardship_case_contact_preference_type_3_type_1(value: str) -> HardshipCaseContactPreferenceType3Type1:
    if value in HARDSHIP_CASE_CONTACT_PREFERENCE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_CASE_CONTACT_PREFERENCE_TYPE_3_TYPE_1_VALUES!r}")
