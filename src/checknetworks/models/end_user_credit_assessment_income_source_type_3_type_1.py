from typing import Literal

EndUserCreditAssessmentIncomeSourceType3Type1 = Literal['other', 'savings', 'wages']

END_USER_CREDIT_ASSESSMENT_INCOME_SOURCE_TYPE_3_TYPE_1_VALUES: set[EndUserCreditAssessmentIncomeSourceType3Type1] = { 'other', 'savings', 'wages',  }

def check_end_user_credit_assessment_income_source_type_3_type_1(value: str) -> EndUserCreditAssessmentIncomeSourceType3Type1:
    if value in END_USER_CREDIT_ASSESSMENT_INCOME_SOURCE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CREDIT_ASSESSMENT_INCOME_SOURCE_TYPE_3_TYPE_1_VALUES!r}")
