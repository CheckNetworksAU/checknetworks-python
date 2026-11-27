from typing import Literal

ServiceHealthStatus = Literal['Acknowledged', 'Complete', 'InProgress']

SERVICE_HEALTH_STATUS_VALUES: set[ServiceHealthStatus] = { 'Acknowledged', 'Complete', 'InProgress',  }

def check_service_health_status(value: str) -> ServiceHealthStatus:
    if value in SERVICE_HEALTH_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_HEALTH_STATUS_VALUES!r}")
