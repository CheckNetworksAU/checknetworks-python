from typing import Literal

ServiceDegradationType = Literal['degradation']

SERVICE_DEGRADATION_TYPE_VALUES: set[ServiceDegradationType] = { 'degradation',  }

def check_service_degradation_type(value: str) -> ServiceDegradationType:
    if value in SERVICE_DEGRADATION_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_DEGRADATION_TYPE_VALUES!r}")
