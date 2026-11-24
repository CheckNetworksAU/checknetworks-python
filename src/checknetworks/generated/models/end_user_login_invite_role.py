from typing import Literal

EndUserLoginInviteRole = Literal['admin', 'billing', 'owner', 'technical']

END_USER_LOGIN_INVITE_ROLE_VALUES: set[EndUserLoginInviteRole] = { 'admin', 'billing', 'owner', 'technical',  }

def check_end_user_login_invite_role(value: str) -> EndUserLoginInviteRole:
    if value in END_USER_LOGIN_INVITE_ROLE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_LOGIN_INVITE_ROLE_VALUES!r}")
