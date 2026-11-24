from typing import Literal

EndUserLoginRoleType3Type1 = Literal['admin', 'billing', 'owner', 'technical']

END_USER_LOGIN_ROLE_TYPE_3_TYPE_1_VALUES: set[EndUserLoginRoleType3Type1] = { 'admin', 'billing', 'owner', 'technical',  }

def check_end_user_login_role_type_3_type_1(value: str) -> EndUserLoginRoleType3Type1:
    if value in END_USER_LOGIN_ROLE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_LOGIN_ROLE_TYPE_3_TYPE_1_VALUES!r}")
