from typing import Literal

CreateAccountUserResponse202ResultRole = Literal['admin', 'billing', 'readonly']

CREATE_ACCOUNT_USER_RESPONSE_202_RESULT_ROLE_VALUES: set[CreateAccountUserResponse202ResultRole] = { 'admin', 'billing', 'readonly',  }

def check_create_account_user_response_202_result_role(value: str) -> CreateAccountUserResponse202ResultRole:
    if value in CREATE_ACCOUNT_USER_RESPONSE_202_RESULT_ROLE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ACCOUNT_USER_RESPONSE_202_RESULT_ROLE_VALUES!r}")
