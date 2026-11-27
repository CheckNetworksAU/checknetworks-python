from typing import Literal

EmergencyAddressListingUsageCode = Literal['B', 'C', 'G', 'N', 'R']

EMERGENCY_ADDRESS_LISTING_USAGE_CODE_VALUES: set[EmergencyAddressListingUsageCode] = { 'B', 'C', 'G', 'N', 'R',  }

def check_emergency_address_listing_usage_code(value: str) -> EmergencyAddressListingUsageCode:
    if value in EMERGENCY_ADDRESS_LISTING_USAGE_CODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EMERGENCY_ADDRESS_LISTING_USAGE_CODE_VALUES!r}")
