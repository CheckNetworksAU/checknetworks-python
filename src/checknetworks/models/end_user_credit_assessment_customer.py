from typing import Literal

EndUserCreditAssessmentCustomer = Literal['existing', 'new']

END_USER_CREDIT_ASSESSMENT_CUSTOMER_VALUES: set[EndUserCreditAssessmentCustomer] = { 'existing', 'new',  }

def check_end_user_credit_assessment_customer(value: str) -> EndUserCreditAssessmentCustomer:
    if value in END_USER_CREDIT_ASSESSMENT_CUSTOMER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CREDIT_ASSESSMENT_CUSTOMER_VALUES!r}")
