from typing import Literal

EndUserDecisionReviewStatus = Literal['completed', 'open']

END_USER_DECISION_REVIEW_STATUS_VALUES: set[EndUserDecisionReviewStatus] = { 'completed', 'open',  }

def check_end_user_decision_review_status(value: str) -> EndUserDecisionReviewStatus:
    if value in END_USER_DECISION_REVIEW_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DECISION_REVIEW_STATUS_VALUES!r}")
