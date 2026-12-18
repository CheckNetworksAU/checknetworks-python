from typing import Literal

TransitServicePrefixesItemRole = Literal['announced', 'assigned', 'linknet']

TRANSIT_SERVICE_PREFIXES_ITEM_ROLE_VALUES: set[TransitServicePrefixesItemRole] = { 'announced', 'assigned', 'linknet',  }

def check_transit_service_prefixes_item_role(value: str) -> TransitServicePrefixesItemRole:
    if value in TRANSIT_SERVICE_PREFIXES_ITEM_ROLE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_SERVICE_PREFIXES_ITEM_ROLE_VALUES!r}")
