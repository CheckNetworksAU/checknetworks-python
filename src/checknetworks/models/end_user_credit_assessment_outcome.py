from typing import Literal

EndUserCreditAssessmentOutcome = Literal['able', 'hardship', 'unable']

END_USER_CREDIT_ASSESSMENT_OUTCOME_VALUES: set[EndUserCreditAssessmentOutcome] = { 'able', 'hardship', 'unable',  }

def check_end_user_credit_assessment_outcome(value: str) -> EndUserCreditAssessmentOutcome:
    if value in END_USER_CREDIT_ASSESSMENT_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CREDIT_ASSESSMENT_OUTCOME_VALUES!r}")
