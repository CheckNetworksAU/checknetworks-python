from typing import Literal

EndUserLoginInviteRoleType3Type1 = Literal['admin', 'billing', 'owner', 'technical']

END_USER_LOGIN_INVITE_ROLE_TYPE_3_TYPE_1_VALUES: set[EndUserLoginInviteRoleType3Type1] = { 'admin', 'billing', 'owner', 'technical',  }

def check_end_user_login_invite_role_type_3_type_1(value: str) -> EndUserLoginInviteRoleType3Type1:
    if value in END_USER_LOGIN_INVITE_ROLE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_LOGIN_INVITE_ROLE_TYPE_3_TYPE_1_VALUES!r}")
