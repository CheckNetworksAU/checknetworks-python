from typing import Literal

PostVpnUsersResponse202ResultUsersItemState = Literal['pending']

POST_VPN_USERS_RESPONSE_202_RESULT_USERS_ITEM_STATE_VALUES: set[PostVpnUsersResponse202ResultUsersItemState] = { 'pending',  }

def check_post_vpn_users_response_202_result_users_item_state(value: str) -> PostVpnUsersResponse202ResultUsersItemState:
    if value in POST_VPN_USERS_RESPONSE_202_RESULT_USERS_ITEM_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_VPN_USERS_RESPONSE_202_RESULT_USERS_ITEM_STATE_VALUES!r}")
