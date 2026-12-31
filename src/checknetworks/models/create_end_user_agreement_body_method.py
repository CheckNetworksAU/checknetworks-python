from typing import Literal

CreateEndUserAgreementBodyMethod = Literal['online', 'phone', 'signed']

CREATE_END_USER_AGREEMENT_BODY_METHOD_VALUES: set[CreateEndUserAgreementBodyMethod] = { 'online', 'phone', 'signed',  }

def check_create_end_user_agreement_body_method(value: str) -> CreateEndUserAgreementBodyMethod:
    if value in CREATE_END_USER_AGREEMENT_BODY_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_AGREEMENT_BODY_METHOD_VALUES!r}")
