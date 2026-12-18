from typing import Literal

PrivateNetworkSiteType = Literal['port', 'service']

PRIVATE_NETWORK_SITE_TYPE_VALUES: set[PrivateNetworkSiteType] = { 'port', 'service',  }

def check_private_network_site_type(value: str) -> PrivateNetworkSiteType:
    if value in PRIVATE_NETWORK_SITE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRIVATE_NETWORK_SITE_TYPE_VALUES!r}")
