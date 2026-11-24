from typing import Literal

EmergencyAddressListingListCode = Literal['LE', 'SA', 'UL']

EMERGENCY_ADDRESS_LISTING_LIST_CODE_VALUES: set[EmergencyAddressListingListCode] = { 'LE', 'SA', 'UL',  }

def check_emergency_address_listing_list_code(value: str) -> EmergencyAddressListingListCode:
    if value in EMERGENCY_ADDRESS_LISTING_LIST_CODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EMERGENCY_ADDRESS_LISTING_LIST_CODE_VALUES!r}")
