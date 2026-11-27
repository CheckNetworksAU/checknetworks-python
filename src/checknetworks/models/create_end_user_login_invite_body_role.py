from typing import Literal

CreateEndUserLoginInviteBodyRole = Literal['admin', 'billing', 'owner', 'technical']

CREATE_END_USER_LOGIN_INVITE_BODY_ROLE_VALUES: set[CreateEndUserLoginInviteBodyRole] = { 'admin', 'billing', 'owner', 'technical',  }

def check_create_end_user_login_invite_body_role(value: str) -> CreateEndUserLoginInviteBodyRole:
    if value in CREATE_END_USER_LOGIN_INVITE_BODY_ROLE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_LOGIN_INVITE_BODY_ROLE_VALUES!r}")
