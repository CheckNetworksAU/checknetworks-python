from typing import Literal

EndUserAgreementMethod = Literal['online', 'phone', 'signed']

END_USER_AGREEMENT_METHOD_VALUES: set[EndUserAgreementMethod] = { 'online', 'phone', 'signed',  }

def check_end_user_agreement_method(value: str) -> EndUserAgreementMethod:
    if value in END_USER_AGREEMENT_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_AGREEMENT_METHOD_VALUES!r}")
