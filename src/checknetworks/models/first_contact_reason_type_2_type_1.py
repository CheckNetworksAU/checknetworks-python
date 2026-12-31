from typing import Literal

FirstContactReasonType2Type1 = Literal['another_party', 'answer_did_not_resolve', 'investigation', 'more_information', 'new_question', 'other']

FIRST_CONTACT_REASON_TYPE_2_TYPE_1_VALUES: set[FirstContactReasonType2Type1] = { 'another_party', 'answer_did_not_resolve', 'investigation', 'more_information', 'new_question', 'other',  }

def check_first_contact_reason_type_2_type_1(value: str) -> FirstContactReasonType2Type1:
    if value in FIRST_CONTACT_REASON_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FIRST_CONTACT_REASON_TYPE_2_TYPE_1_VALUES!r}")
