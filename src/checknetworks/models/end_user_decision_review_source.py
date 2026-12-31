from typing import Literal

EndUserDecisionReviewSource = Literal['link', 'portal', 'wholesaler']

END_USER_DECISION_REVIEW_SOURCE_VALUES: set[EndUserDecisionReviewSource] = { 'link', 'portal', 'wholesaler',  }

def check_end_user_decision_review_source(value: str) -> EndUserDecisionReviewSource:
    if value in END_USER_DECISION_REVIEW_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DECISION_REVIEW_SOURCE_VALUES!r}")
