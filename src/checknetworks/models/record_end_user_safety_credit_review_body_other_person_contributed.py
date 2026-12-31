from typing import Literal

RecordEndUserSafetyCreditReviewBodyOtherPersonContributed = Literal['no', 'not_known', 'yes']

RECORD_END_USER_SAFETY_CREDIT_REVIEW_BODY_OTHER_PERSON_CONTRIBUTED_VALUES: set[RecordEndUserSafetyCreditReviewBodyOtherPersonContributed] = { 'no', 'not_known', 'yes',  }

def check_record_end_user_safety_credit_review_body_other_person_contributed(value: str) -> RecordEndUserSafetyCreditReviewBodyOtherPersonContributed:
    if value in RECORD_END_USER_SAFETY_CREDIT_REVIEW_BODY_OTHER_PERSON_CONTRIBUTED_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORD_END_USER_SAFETY_CREDIT_REVIEW_BODY_OTHER_PERSON_CONTRIBUTED_VALUES!r}")
