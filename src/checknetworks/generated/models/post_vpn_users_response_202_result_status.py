from typing import Literal

PostVpnUsersResponse202ResultStatus = Literal['pending']

POST_VPN_USERS_RESPONSE_202_RESULT_STATUS_VALUES: set[PostVpnUsersResponse202ResultStatus] = { 'pending',  }

def check_post_vpn_users_response_202_result_status(value: str) -> PostVpnUsersResponse202ResultStatus:
    if value in POST_VPN_USERS_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_VPN_USERS_RESPONSE_202_RESULT_STATUS_VALUES!r}")
