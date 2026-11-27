from typing import Literal

DiagnosticsTestResultStatus = Literal['Accepted', 'Cancelled', 'Completed', 'InProgress', 'Rejected']

DIAGNOSTICS_TEST_RESULT_STATUS_VALUES: set[DiagnosticsTestResultStatus] = { 'Accepted', 'Cancelled', 'Completed', 'InProgress', 'Rejected',  }

def check_diagnostics_test_result_status(value: str) -> DiagnosticsTestResultStatus:
    if value in DIAGNOSTICS_TEST_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DIAGNOSTICS_TEST_RESULT_STATUS_VALUES!r}")
