from typing import Literal

EndUserDecisionReviewOutcomeType2Type1 = Literal['overturned', 'upheld']

END_USER_DECISION_REVIEW_OUTCOME_TYPE_2_TYPE_1_VALUES: set[EndUserDecisionReviewOutcomeType2Type1] = { 'overturned', 'upheld',  }

def check_end_user_decision_review_outcome_type_2_type_1(value: str) -> EndUserDecisionReviewOutcomeType2Type1:
    if value in END_USER_DECISION_REVIEW_OUTCOME_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DECISION_REVIEW_OUTCOME_TYPE_2_TYPE_1_VALUES!r}")
