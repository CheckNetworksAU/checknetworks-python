from typing import Literal

EndUserCreditAssessmentEmploymentType2Type1 = Literal['casual', 'full_time', 'part_time', 'permanent']

END_USER_CREDIT_ASSESSMENT_EMPLOYMENT_TYPE_2_TYPE_1_VALUES: set[EndUserCreditAssessmentEmploymentType2Type1] = { 'casual', 'full_time', 'part_time', 'permanent',  }

def check_end_user_credit_assessment_employment_type_2_type_1(value: str) -> EndUserCreditAssessmentEmploymentType2Type1:
    if value in END_USER_CREDIT_ASSESSMENT_EMPLOYMENT_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CREDIT_ASSESSMENT_EMPLOYMENT_TYPE_2_TYPE_1_VALUES!r}")
