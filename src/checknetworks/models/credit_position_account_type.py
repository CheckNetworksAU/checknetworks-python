from typing import Literal

CreditPositionAccountType = Literal['postpaid', 'prepaid']

CREDIT_POSITION_ACCOUNT_TYPE_VALUES: set[CreditPositionAccountType] = { 'postpaid', 'prepaid',  }

def check_credit_position_account_type(value: str) -> CreditPositionAccountType:
    if value in CREDIT_POSITION_ACCOUNT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREDIT_POSITION_ACCOUNT_TYPE_VALUES!r}")
