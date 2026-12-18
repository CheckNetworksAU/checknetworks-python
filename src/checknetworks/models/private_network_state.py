from typing import Literal

PrivateNetworkState = Literal['active', 'removed']

PRIVATE_NETWORK_STATE_VALUES: set[PrivateNetworkState] = { 'active', 'removed',  }

def check_private_network_state(value: str) -> PrivateNetworkState:
    if value in PRIVATE_NETWORK_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRIVATE_NETWORK_STATE_VALUES!r}")
