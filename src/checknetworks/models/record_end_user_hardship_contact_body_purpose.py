from typing import Literal

RecordEndUserHardshipContactBodyPurpose = Literal['credit_action', 'general', 'missed_instalment', 'review']

RECORD_END_USER_HARDSHIP_CONTACT_BODY_PURPOSE_VALUES: set[RecordEndUserHardshipContactBodyPurpose] = { 'credit_action', 'general', 'missed_instalment', 'review',  }

def check_record_end_user_hardship_contact_body_purpose(value: str) -> RecordEndUserHardshipContactBodyPurpose:
    if value in RECORD_END_USER_HARDSHIP_CONTACT_BODY_PURPOSE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORD_END_USER_HARDSHIP_CONTACT_BODY_PURPOSE_VALUES!r}")
