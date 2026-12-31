from typing import Literal

CreateEndUserCreditAssessmentBodyCustomer = Literal['existing', 'new']

CREATE_END_USER_CREDIT_ASSESSMENT_BODY_CUSTOMER_VALUES: set[CreateEndUserCreditAssessmentBodyCustomer] = { 'existing', 'new',  }

def check_create_end_user_credit_assessment_body_customer(value: str) -> CreateEndUserCreditAssessmentBodyCustomer:
    if value in CREATE_END_USER_CREDIT_ASSESSMENT_BODY_CUSTOMER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_CREDIT_ASSESSMENT_BODY_CUSTOMER_VALUES!r}")
