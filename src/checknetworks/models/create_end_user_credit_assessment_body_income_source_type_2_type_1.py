from typing import Literal

CreateEndUserCreditAssessmentBodyIncomeSourceType2Type1 = Literal['other', 'savings', 'wages']

CREATE_END_USER_CREDIT_ASSESSMENT_BODY_INCOME_SOURCE_TYPE_2_TYPE_1_VALUES: set[CreateEndUserCreditAssessmentBodyIncomeSourceType2Type1] = { 'other', 'savings', 'wages',  }

def check_create_end_user_credit_assessment_body_income_source_type_2_type_1(value: str) -> CreateEndUserCreditAssessmentBodyIncomeSourceType2Type1:
    if value in CREATE_END_USER_CREDIT_ASSESSMENT_BODY_INCOME_SOURCE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_CREDIT_ASSESSMENT_BODY_INCOME_SOURCE_TYPE_2_TYPE_1_VALUES!r}")
