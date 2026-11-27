from typing import Literal

AccountInviteRole = Literal['admin', 'billing', 'owner', 'readonly']

ACCOUNT_INVITE_ROLE_VALUES: set[AccountInviteRole] = { 'admin', 'billing', 'owner', 'readonly',  }

def check_account_invite_role(value: str) -> AccountInviteRole:
    if value in ACCOUNT_INVITE_ROLE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ACCOUNT_INVITE_ROLE_VALUES!r}")
