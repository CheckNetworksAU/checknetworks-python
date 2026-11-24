from typing import Literal

EmergencyAddressCountry = Literal['AU']

EMERGENCY_ADDRESS_COUNTRY_VALUES: set[EmergencyAddressCountry] = { 'AU',  }

def check_emergency_address_country(value: str) -> EmergencyAddressCountry:
    if value in EMERGENCY_ADDRESS_COUNTRY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EMERGENCY_ADDRESS_COUNTRY_VALUES!r}")
