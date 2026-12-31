from typing import Literal

RecordEndUserSafetyCreditReviewBodyAgreedActions = Literal['done', 'none_agreed']

RECORD_END_USER_SAFETY_CREDIT_REVIEW_BODY_AGREED_ACTIONS_VALUES: set[RecordEndUserSafetyCreditReviewBodyAgreedActions] = { 'done', 'none_agreed',  }

def check_record_end_user_safety_credit_review_body_agreed_actions(value: str) -> RecordEndUserSafetyCreditReviewBodyAgreedActions:
    if value in RECORD_END_USER_SAFETY_CREDIT_REVIEW_BODY_AGREED_ACTIONS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORD_END_USER_SAFETY_CREDIT_REVIEW_BODY_AGREED_ACTIONS_VALUES!r}")
