from typing import Literal

ServiceDegradationStatus = Literal['open', 'resolved']

SERVICE_DEGRADATION_STATUS_VALUES: set[ServiceDegradationStatus] = { 'open', 'resolved',  }

def check_service_degradation_status(value: str) -> ServiceDegradationStatus:
    if value in SERVICE_DEGRADATION_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_DEGRADATION_STATUS_VALUES!r}")
