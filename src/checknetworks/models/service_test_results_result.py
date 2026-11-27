from typing import Literal

ServiceTestResultsResult = Literal['Failed', 'Passed']

SERVICE_TEST_RESULTS_RESULT_VALUES: set[ServiceTestResultsResult] = { 'Failed', 'Passed',  }

def check_service_test_results_result(value: str) -> ServiceTestResultsResult:
    if value in SERVICE_TEST_RESULTS_RESULT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_TEST_RESULTS_RESULT_VALUES!r}")
