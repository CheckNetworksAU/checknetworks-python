from typing import Literal

DataDiagnosticTestResult = Literal['failed', 'none', 'passed']

DATA_DIAGNOSTIC_TEST_RESULT_VALUES: set[DataDiagnosticTestResult] = { 'failed', 'none', 'passed',  }

def check_data_diagnostic_test_result(value: str) -> DataDiagnosticTestResult:
    if value in DATA_DIAGNOSTIC_TEST_RESULT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_DIAGNOSTIC_TEST_RESULT_VALUES!r}")
