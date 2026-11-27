from typing import Literal

AssessEndUserHardshipBodyDecision = Literal['approve', 'decline']

ASSESS_END_USER_HARDSHIP_BODY_DECISION_VALUES: set[AssessEndUserHardshipBodyDecision] = { 'approve', 'decline',  }

def check_assess_end_user_hardship_body_decision(value: str) -> AssessEndUserHardshipBodyDecision:
    if value in ASSESS_END_USER_HARDSHIP_BODY_DECISION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ASSESS_END_USER_HARDSHIP_BODY_DECISION_VALUES!r}")
