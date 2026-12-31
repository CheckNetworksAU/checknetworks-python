from typing import Literal

CreateEndUserCreditAssessmentBodyEmploymentType3Type1 = Literal['casual', 'full_time', 'part_time', 'permanent']

CREATE_END_USER_CREDIT_ASSESSMENT_BODY_EMPLOYMENT_TYPE_3_TYPE_1_VALUES: set[CreateEndUserCreditAssessmentBodyEmploymentType3Type1] = { 'casual', 'full_time', 'part_time', 'permanent',  }

def check_create_end_user_credit_assessment_body_employment_type_3_type_1(value: str) -> CreateEndUserCreditAssessmentBodyEmploymentType3Type1:
    if value in CREATE_END_USER_CREDIT_ASSESSMENT_BODY_EMPLOYMENT_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_CREDIT_ASSESSMENT_BODY_EMPLOYMENT_TYPE_3_TYPE_1_VALUES!r}")
