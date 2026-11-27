from typing import Literal

CloseEndUserDisputeBodyOutcome = Literal['no_change', 'reject']

CLOSE_END_USER_DISPUTE_BODY_OUTCOME_VALUES: set[CloseEndUserDisputeBodyOutcome] = { 'no_change', 'reject',  }

def check_close_end_user_dispute_body_outcome(value: str) -> CloseEndUserDisputeBodyOutcome:
    if value in CLOSE_END_USER_DISPUTE_BODY_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CLOSE_END_USER_DISPUTE_BODY_OUTCOME_VALUES!r}")
