from typing import Literal

EndUserCreditAssessmentEmploymentType1 = Literal['casual', 'full_time', 'part_time', 'permanent']

END_USER_CREDIT_ASSESSMENT_EMPLOYMENT_TYPE_1_VALUES: set[EndUserCreditAssessmentEmploymentType1] = { 'casual', 'full_time', 'part_time', 'permanent',  }

def check_end_user_credit_assessment_employment_type_1(value: str) -> EndUserCreditAssessmentEmploymentType1:
    if value in END_USER_CREDIT_ASSESSMENT_EMPLOYMENT_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CREDIT_ASSESSMENT_EMPLOYMENT_TYPE_1_VALUES!r}")
