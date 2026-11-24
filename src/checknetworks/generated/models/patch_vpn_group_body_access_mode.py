from typing import Literal

PatchVpnGroupBodyAccessMode = Literal['full', 'split']

PATCH_VPN_GROUP_BODY_ACCESS_MODE_VALUES: set[PatchVpnGroupBodyAccessMode] = { 'full', 'split',  }

def check_patch_vpn_group_body_access_mode(value: str) -> PatchVpnGroupBodyAccessMode:
    if value in PATCH_VPN_GROUP_BODY_ACCESS_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_VPN_GROUP_BODY_ACCESS_MODE_VALUES!r}")
