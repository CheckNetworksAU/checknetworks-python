from typing import Literal

UpdateEndUserOpenDecisionReviewBodyOutcome = Literal['overturned', 'upheld']

UPDATE_END_USER_OPEN_DECISION_REVIEW_BODY_OUTCOME_VALUES: set[UpdateEndUserOpenDecisionReviewBodyOutcome] = { 'overturned', 'upheld',  }

def check_update_end_user_open_decision_review_body_outcome(value: str) -> UpdateEndUserOpenDecisionReviewBodyOutcome:
    if value in UPDATE_END_USER_OPEN_DECISION_REVIEW_BODY_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_END_USER_OPEN_DECISION_REVIEW_BODY_OUTCOME_VALUES!r}")
