from typing import Literal

OpticommServiceHealthStatus = Literal['Complete', 'InProgress']

OPTICOMM_SERVICE_HEALTH_STATUS_VALUES: set[OpticommServiceHealthStatus] = { 'Complete', 'InProgress',  }

def check_opticomm_service_health_status(value: str) -> OpticommServiceHealthStatus:
    if value in OPTICOMM_SERVICE_HEALTH_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_SERVICE_HEALTH_STATUS_VALUES!r}")
