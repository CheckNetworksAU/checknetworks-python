from typing import Literal

PrivateNetworkSitePathState = Literal['applied', 'cut', 'failed', 'pending', 'removed']

PRIVATE_NETWORK_SITE_PATH_STATE_VALUES: set[PrivateNetworkSitePathState] = { 'applied', 'cut', 'failed', 'pending', 'removed',  }

def check_private_network_site_path_state(value: str) -> PrivateNetworkSitePathState:
    if value in PRIVATE_NETWORK_SITE_PATH_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRIVATE_NETWORK_SITE_PATH_STATE_VALUES!r}")
