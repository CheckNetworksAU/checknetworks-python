from typing import Literal

CreateEndUserCreditAssessmentBodyOutcome = Literal['able', 'hardship', 'unable']

CREATE_END_USER_CREDIT_ASSESSMENT_BODY_OUTCOME_VALUES: set[CreateEndUserCreditAssessmentBodyOutcome] = { 'able', 'hardship', 'unable',  }

def check_create_end_user_credit_assessment_body_outcome(value: str) -> CreateEndUserCreditAssessmentBodyOutcome:
    if value in CREATE_END_USER_CREDIT_ASSESSMENT_BODY_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_CREDIT_ASSESSMENT_BODY_OUTCOME_VALUES!r}")
