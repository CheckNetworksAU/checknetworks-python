from typing import Literal

EmergencyAddressDirectoryAddressStateType1 = Literal['ACT', 'NSW', 'NT', 'OT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

EMERGENCY_ADDRESS_DIRECTORY_ADDRESS_STATE_TYPE_1_VALUES: set[EmergencyAddressDirectoryAddressStateType1] = { 'ACT', 'NSW', 'NT', 'OT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_emergency_address_directory_address_state_type_1(value: str) -> EmergencyAddressDirectoryAddressStateType1:
    if value in EMERGENCY_ADDRESS_DIRECTORY_ADDRESS_STATE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EMERGENCY_ADDRESS_DIRECTORY_ADDRESS_STATE_TYPE_1_VALUES!r}")
