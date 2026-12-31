from typing import Literal

CreateEndUserPaymentMethodSetupResponse201ResultMethod = Literal['card', 'direct_debit']

CREATE_END_USER_PAYMENT_METHOD_SETUP_RESPONSE_201_RESULT_METHOD_VALUES: set[CreateEndUserPaymentMethodSetupResponse201ResultMethod] = { 'card', 'direct_debit',  }

def check_create_end_user_payment_method_setup_response_201_result_method(value: str) -> CreateEndUserPaymentMethodSetupResponse201ResultMethod:
    if value in CREATE_END_USER_PAYMENT_METHOD_SETUP_RESPONSE_201_RESULT_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_PAYMENT_METHOD_SETUP_RESPONSE_201_RESULT_METHOD_VALUES!r}")
