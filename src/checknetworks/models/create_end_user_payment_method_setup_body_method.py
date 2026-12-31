from typing import Literal

CreateEndUserPaymentMethodSetupBodyMethod = Literal['card', 'direct_debit']

CREATE_END_USER_PAYMENT_METHOD_SETUP_BODY_METHOD_VALUES: set[CreateEndUserPaymentMethodSetupBodyMethod] = { 'card', 'direct_debit',  }

def check_create_end_user_payment_method_setup_body_method(value: str) -> CreateEndUserPaymentMethodSetupBodyMethod:
    if value in CREATE_END_USER_PAYMENT_METHOD_SETUP_BODY_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_PAYMENT_METHOD_SETUP_BODY_METHOD_VALUES!r}")
