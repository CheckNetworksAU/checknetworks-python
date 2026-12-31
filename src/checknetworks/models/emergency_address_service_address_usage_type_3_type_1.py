from typing import Literal

EmergencyAddressServiceAddressUsageType3Type1 = Literal['fixed', 'nomadic']

EMERGENCY_ADDRESS_SERVICE_ADDRESS_USAGE_TYPE_3_TYPE_1_VALUES: set[EmergencyAddressServiceAddressUsageType3Type1] = { 'fixed', 'nomadic',  }

def check_emergency_address_service_address_usage_type_3_type_1(value: str) -> EmergencyAddressServiceAddressUsageType3Type1:
    if value in EMERGENCY_ADDRESS_SERVICE_ADDRESS_USAGE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EMERGENCY_ADDRESS_SERVICE_ADDRESS_USAGE_TYPE_3_TYPE_1_VALUES!r}")
