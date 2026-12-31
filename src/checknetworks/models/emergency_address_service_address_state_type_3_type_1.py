from typing import Literal

EmergencyAddressServiceAddressStateType3Type1 = Literal['ACT', 'NSW', 'NT', 'OT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

EMERGENCY_ADDRESS_SERVICE_ADDRESS_STATE_TYPE_3_TYPE_1_VALUES: set[EmergencyAddressServiceAddressStateType3Type1] = { 'ACT', 'NSW', 'NT', 'OT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_emergency_address_service_address_state_type_3_type_1(value: str) -> EmergencyAddressServiceAddressStateType3Type1:
    if value in EMERGENCY_ADDRESS_SERVICE_ADDRESS_STATE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EMERGENCY_ADDRESS_SERVICE_ADDRESS_STATE_TYPE_3_TYPE_1_VALUES!r}")
