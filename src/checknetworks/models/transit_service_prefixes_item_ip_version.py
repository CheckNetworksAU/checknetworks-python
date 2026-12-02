from typing import Literal

TransitServicePrefixesItemIpVersion = Literal[4, 6]

TRANSIT_SERVICE_PREFIXES_ITEM_IP_VERSION_VALUES: set[TransitServicePrefixesItemIpVersion] = { 4, 6,  }

def check_transit_service_prefixes_item_ip_version(value: int) -> TransitServicePrefixesItemIpVersion:
    if value in TRANSIT_SERVICE_PREFIXES_ITEM_IP_VERSION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_SERVICE_PREFIXES_ITEM_IP_VERSION_VALUES!r}")
