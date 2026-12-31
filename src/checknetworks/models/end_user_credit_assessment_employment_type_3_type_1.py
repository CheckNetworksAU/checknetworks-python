from typing import Literal

EndUserCreditAssessmentEmploymentType3Type1 = Literal['casual', 'full_time', 'part_time', 'permanent']

END_USER_CREDIT_ASSESSMENT_EMPLOYMENT_TYPE_3_TYPE_1_VALUES: set[EndUserCreditAssessmentEmploymentType3Type1] = { 'casual', 'full_time', 'part_time', 'permanent',  }

def check_end_user_credit_assessment_employment_type_3_type_1(value: str) -> EndUserCreditAssessmentEmploymentType3Type1:
    if value in END_USER_CREDIT_ASSESSMENT_EMPLOYMENT_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CREDIT_ASSESSMENT_EMPLOYMENT_TYPE_3_TYPE_1_VALUES!r}")
