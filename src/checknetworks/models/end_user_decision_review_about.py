from typing import Literal

EndUserDecisionReviewAbout = Literal['notice', 'suspension']

END_USER_DECISION_REVIEW_ABOUT_VALUES: set[EndUserDecisionReviewAbout] = { 'notice', 'suspension',  }

def check_end_user_decision_review_about(value: str) -> EndUserDecisionReviewAbout:
    if value in END_USER_DECISION_REVIEW_ABOUT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DECISION_REVIEW_ABOUT_VALUES!r}")
