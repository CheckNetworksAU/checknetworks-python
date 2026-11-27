from typing import Literal

ServiceTestStatus = Literal['Cancelled', 'Completed', 'InProgress']

SERVICE_TEST_STATUS_VALUES: set[ServiceTestStatus] = { 'Cancelled', 'Completed', 'InProgress',  }

def check_service_test_status(value: str) -> ServiceTestStatus:
    if value in SERVICE_TEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_TEST_STATUS_VALUES!r}")
