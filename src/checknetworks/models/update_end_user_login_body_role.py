from typing import Literal

UpdateEndUserLoginBodyRole = Literal['admin', 'billing', 'owner', 'technical']

UPDATE_END_USER_LOGIN_BODY_ROLE_VALUES: set[UpdateEndUserLoginBodyRole] = { 'admin', 'billing', 'owner', 'technical',  }

def check_update_end_user_login_body_role(value: str) -> UpdateEndUserLoginBodyRole:
    if value in UPDATE_END_USER_LOGIN_BODY_ROLE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_END_USER_LOGIN_BODY_ROLE_VALUES!r}")
