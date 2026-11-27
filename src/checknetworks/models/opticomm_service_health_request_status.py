from typing import Literal

OpticommServiceHealthRequestStatus = Literal['complete', 'failed', 'requested']

OPTICOMM_SERVICE_HEALTH_REQUEST_STATUS_VALUES: set[OpticommServiceHealthRequestStatus] = { 'complete', 'failed', 'requested',  }

def check_opticomm_service_health_request_status(value: str) -> OpticommServiceHealthRequestStatus:
    if value in OPTICOMM_SERVICE_HEALTH_REQUEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_SERVICE_HEALTH_REQUEST_STATUS_VALUES!r}")
