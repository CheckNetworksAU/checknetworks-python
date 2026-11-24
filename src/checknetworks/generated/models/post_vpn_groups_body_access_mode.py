from typing import Literal

PostVpnGroupsBodyAccessMode = Literal['full', 'split']

POST_VPN_GROUPS_BODY_ACCESS_MODE_VALUES: set[PostVpnGroupsBodyAccessMode] = { 'full', 'split',  }

def check_post_vpn_groups_body_access_mode(value: str) -> PostVpnGroupsBodyAccessMode:
    if value in POST_VPN_GROUPS_BODY_ACCESS_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_VPN_GROUPS_BODY_ACCESS_MODE_VALUES!r}")
