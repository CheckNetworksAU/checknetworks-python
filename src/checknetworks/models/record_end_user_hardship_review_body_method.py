from typing import Literal

RecordEndUserHardshipReviewBodyMethod = Literal['email', 'in_person', 'phone', 'post', 'sms']

RECORD_END_USER_HARDSHIP_REVIEW_BODY_METHOD_VALUES: set[RecordEndUserHardshipReviewBodyMethod] = { 'email', 'in_person', 'phone', 'post', 'sms',  }

def check_record_end_user_hardship_review_body_method(value: str) -> RecordEndUserHardshipReviewBodyMethod:
    if value in RECORD_END_USER_HARDSHIP_REVIEW_BODY_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORD_END_USER_HARDSHIP_REVIEW_BODY_METHOD_VALUES!r}")
