from typing import Literal

PrivateNetworkKind = Literal['manySite', 'routed', 'twoSite']

PRIVATE_NETWORK_KIND_VALUES: set[PrivateNetworkKind] = { 'manySite', 'routed', 'twoSite',  }

def check_private_network_kind(value: str) -> PrivateNetworkKind:
    if value in PRIVATE_NETWORK_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRIVATE_NETWORK_KIND_VALUES!r}")
