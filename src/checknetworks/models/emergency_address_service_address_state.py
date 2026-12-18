from typing import Literal

EmergencyAddressServiceAddressState = Literal['ACT', 'NSW', 'NT', 'OT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

EMERGENCY_ADDRESS_SERVICE_ADDRESS_STATE_VALUES: set[EmergencyAddressServiceAddressState] = { 'ACT', 'NSW', 'NT', 'OT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_emergency_address_service_address_state(value: str) -> EmergencyAddressServiceAddressState:
    if value in EMERGENCY_ADDRESS_SERVICE_ADDRESS_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EMERGENCY_ADDRESS_SERVICE_ADDRESS_STATE_VALUES!r}")
