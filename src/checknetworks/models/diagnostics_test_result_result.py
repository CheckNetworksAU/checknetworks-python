from typing import Literal

DiagnosticsTestResultResult = Literal['Failed', 'Passed']

DIAGNOSTICS_TEST_RESULT_RESULT_VALUES: set[DiagnosticsTestResultResult] = { 'Failed', 'Passed',  }

def check_diagnostics_test_result_result(value: str) -> DiagnosticsTestResultResult:
    if value in DIAGNOSTICS_TEST_RESULT_RESULT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DIAGNOSTICS_TEST_RESULT_RESULT_VALUES!r}")
