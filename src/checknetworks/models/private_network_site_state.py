from typing import Literal

PrivateNetworkSiteState = Literal['active', 'cut', 'removed']

PRIVATE_NETWORK_SITE_STATE_VALUES: set[PrivateNetworkSiteState] = { 'active', 'cut', 'removed',  }

def check_private_network_site_state(value: str) -> PrivateNetworkSiteState:
    if value in PRIVATE_NETWORK_SITE_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRIVATE_NETWORK_SITE_STATE_VALUES!r}")
