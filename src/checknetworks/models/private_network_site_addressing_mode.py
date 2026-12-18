from typing import Literal

PrivateNetworkSiteAddressingMode = Literal['dhcp', 'static']

PRIVATE_NETWORK_SITE_ADDRESSING_MODE_VALUES: set[PrivateNetworkSiteAddressingMode] = { 'dhcp', 'static',  }

def check_private_network_site_addressing_mode(value: str) -> PrivateNetworkSiteAddressingMode:
    if value in PRIVATE_NETWORK_SITE_ADDRESSING_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRIVATE_NETWORK_SITE_ADDRESSING_MODE_VALUES!r}")
