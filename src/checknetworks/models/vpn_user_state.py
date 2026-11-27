from typing import Literal

VpnUserState = Literal['active', 'provisioning', 'suspended']

VPN_USER_STATE_VALUES: set[VpnUserState] = { 'active', 'provisioning', 'suspended',  }

def check_vpn_user_state(value: str) -> VpnUserState:
    if value in VPN_USER_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VPN_USER_STATE_VALUES!r}")
