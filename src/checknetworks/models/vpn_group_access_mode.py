from typing import Literal

VpnGroupAccessMode = Literal['full', 'split']

VPN_GROUP_ACCESS_MODE_VALUES: set[VpnGroupAccessMode] = { 'full', 'split',  }

def check_vpn_group_access_mode(value: str) -> VpnGroupAccessMode:
    if value in VPN_GROUP_ACCESS_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VPN_GROUP_ACCESS_MODE_VALUES!r}")
