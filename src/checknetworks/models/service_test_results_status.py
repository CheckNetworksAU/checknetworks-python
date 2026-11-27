from typing import Literal

ServiceTestResultsStatus = Literal['Cancelled', 'Completed', 'InProgress']

SERVICE_TEST_RESULTS_STATUS_VALUES: set[ServiceTestResultsStatus] = { 'Cancelled', 'Completed', 'InProgress',  }

def check_service_test_results_status(value: str) -> ServiceTestResultsStatus:
    if value in SERVICE_TEST_RESULTS_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_TEST_RESULTS_STATUS_VALUES!r}")
