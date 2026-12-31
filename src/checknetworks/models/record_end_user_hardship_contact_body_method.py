from typing import Literal

RecordEndUserHardshipContactBodyMethod = Literal['email', 'in_person', 'phone', 'post', 'sms']

RECORD_END_USER_HARDSHIP_CONTACT_BODY_METHOD_VALUES: set[RecordEndUserHardshipContactBodyMethod] = { 'email', 'in_person', 'phone', 'post', 'sms',  }

def check_record_end_user_hardship_contact_body_method(value: str) -> RecordEndUserHardshipContactBodyMethod:
    if value in RECORD_END_USER_HARDSHIP_CONTACT_BODY_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORD_END_USER_HARDSHIP_CONTACT_BODY_METHOD_VALUES!r}")
