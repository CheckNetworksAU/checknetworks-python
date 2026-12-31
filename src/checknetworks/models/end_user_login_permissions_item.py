from typing import Literal

EndUserLoginPermissionsItem = Literal['billing', 'changes', 'logins', 'technical']

END_USER_LOGIN_PERMISSIONS_ITEM_VALUES: set[EndUserLoginPermissionsItem] = { 'billing', 'changes', 'logins', 'technical',  }

def check_end_user_login_permissions_item(value: str) -> EndUserLoginPermissionsItem:
    if value in END_USER_LOGIN_PERMISSIONS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_LOGIN_PERMISSIONS_ITEM_VALUES!r}")
