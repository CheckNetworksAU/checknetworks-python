from typing import Literal

AccountInviteStatus = Literal['expired', 'pending']

ACCOUNT_INVITE_STATUS_VALUES: set[AccountInviteStatus] = { 'expired', 'pending',  }

def check_account_invite_status(value: str) -> AccountInviteStatus:
    if value in ACCOUNT_INVITE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ACCOUNT_INVITE_STATUS_VALUES!r}")
