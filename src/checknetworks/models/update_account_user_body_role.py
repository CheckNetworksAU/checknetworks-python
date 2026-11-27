from typing import Literal

UpdateAccountUserBodyRole = Literal['admin', 'billing', 'readonly']

UPDATE_ACCOUNT_USER_BODY_ROLE_VALUES: set[UpdateAccountUserBodyRole] = { 'admin', 'billing', 'readonly',  }

def check_update_account_user_body_role(value: str) -> UpdateAccountUserBodyRole:
    if value in UPDATE_ACCOUNT_USER_BODY_ROLE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_ACCOUNT_USER_BODY_ROLE_VALUES!r}")
