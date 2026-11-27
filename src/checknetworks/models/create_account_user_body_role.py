from typing import Literal

CreateAccountUserBodyRole = Literal['admin', 'billing', 'readonly']

CREATE_ACCOUNT_USER_BODY_ROLE_VALUES: set[CreateAccountUserBodyRole] = { 'admin', 'billing', 'readonly',  }

def check_create_account_user_body_role(value: str) -> CreateAccountUserBodyRole:
    if value in CREATE_ACCOUNT_USER_BODY_ROLE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ACCOUNT_USER_BODY_ROLE_VALUES!r}")
