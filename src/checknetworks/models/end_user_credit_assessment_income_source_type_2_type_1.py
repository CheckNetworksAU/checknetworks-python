from typing import Literal

EndUserCreditAssessmentIncomeSourceType2Type1 = Literal['other', 'savings', 'wages']

END_USER_CREDIT_ASSESSMENT_INCOME_SOURCE_TYPE_2_TYPE_1_VALUES: set[EndUserCreditAssessmentIncomeSourceType2Type1] = { 'other', 'savings', 'wages',  }

def check_end_user_credit_assessment_income_source_type_2_type_1(value: str) -> EndUserCreditAssessmentIncomeSourceType2Type1:
    if value in END_USER_CREDIT_ASSESSMENT_INCOME_SOURCE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CREDIT_ASSESSMENT_INCOME_SOURCE_TYPE_2_TYPE_1_VALUES!r}")
