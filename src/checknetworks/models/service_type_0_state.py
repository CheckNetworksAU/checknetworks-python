from typing import Literal

ServiceType0State = Literal['active', 'decommissioned', 'pending', 'suspended']

SERVICE_TYPE_0_STATE_VALUES: set[ServiceType0State] = { 'active', 'decommissioned', 'pending', 'suspended',  }

def check_service_type_0_state(value: str) -> ServiceType0State:
    if value in SERVICE_TYPE_0_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_TYPE_0_STATE_VALUES!r}")
