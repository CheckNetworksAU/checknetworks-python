from typing import Literal

OpticommDiagnosticTestStatus = Literal['Accepted', 'Cancelled', 'Completed', 'InProgress', 'Rejected']

OPTICOMM_DIAGNOSTIC_TEST_STATUS_VALUES: set[OpticommDiagnosticTestStatus] = { 'Accepted', 'Cancelled', 'Completed', 'InProgress', 'Rejected',  }

def check_opticomm_diagnostic_test_status(value: str) -> OpticommDiagnosticTestStatus:
    if value in OPTICOMM_DIAGNOSTIC_TEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_DIAGNOSTIC_TEST_STATUS_VALUES!r}")
