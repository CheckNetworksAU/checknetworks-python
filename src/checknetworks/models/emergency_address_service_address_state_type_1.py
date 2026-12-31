from typing import Literal

EmergencyAddressServiceAddressStateType1 = Literal['ACT', 'NSW', 'NT', 'OT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

EMERGENCY_ADDRESS_SERVICE_ADDRESS_STATE_TYPE_1_VALUES: set[EmergencyAddressServiceAddressStateType1] = { 'ACT', 'NSW', 'NT', 'OT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_emergency_address_service_address_state_type_1(value: str) -> EmergencyAddressServiceAddressStateType1:
    if value in EMERGENCY_ADDRESS_SERVICE_ADDRESS_STATE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EMERGENCY_ADDRESS_SERVICE_ADDRESS_STATE_TYPE_1_VALUES!r}")
