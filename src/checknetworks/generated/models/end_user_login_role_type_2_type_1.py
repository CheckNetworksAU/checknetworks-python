from typing import Literal

EndUserLoginRoleType2Type1 = Literal['admin', 'billing', 'owner', 'technical']

END_USER_LOGIN_ROLE_TYPE_2_TYPE_1_VALUES: set[EndUserLoginRoleType2Type1] = { 'admin', 'billing', 'owner', 'technical',  }

def check_end_user_login_role_type_2_type_1(value: str) -> EndUserLoginRoleType2Type1:
    if value in END_USER_LOGIN_ROLE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_LOGIN_ROLE_TYPE_2_TYPE_1_VALUES!r}")
