from typing import Literal

RecordEndUserHardshipNoticeGivenBodyMethod = Literal['email', 'in_person', 'post']

RECORD_END_USER_HARDSHIP_NOTICE_GIVEN_BODY_METHOD_VALUES: set[RecordEndUserHardshipNoticeGivenBodyMethod] = { 'email', 'in_person', 'post',  }

def check_record_end_user_hardship_notice_given_body_method(value: str) -> RecordEndUserHardshipNoticeGivenBodyMethod:
    if value in RECORD_END_USER_HARDSHIP_NOTICE_GIVEN_BODY_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORD_END_USER_HARDSHIP_NOTICE_GIVEN_BODY_METHOD_VALUES!r}")
