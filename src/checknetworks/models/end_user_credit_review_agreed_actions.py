from typing import Literal

EndUserCreditReviewAgreedActions = Literal['done', 'none_agreed']

END_USER_CREDIT_REVIEW_AGREED_ACTIONS_VALUES: set[EndUserCreditReviewAgreedActions] = { 'done', 'none_agreed',  }

def check_end_user_credit_review_agreed_actions(value: str) -> EndUserCreditReviewAgreedActions:
    if value in END_USER_CREDIT_REVIEW_AGREED_ACTIONS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CREDIT_REVIEW_AGREED_ACTIONS_VALUES!r}")
