from typing import Literal

DiagnosticsTestStatus = Literal['Acknowledged']

DIAGNOSTICS_TEST_STATUS_VALUES: set[DiagnosticsTestStatus] = { 'Acknowledged',  }

def check_diagnostics_test_status(value: str) -> DiagnosticsTestStatus:
    if value in DIAGNOSTICS_TEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DIAGNOSTICS_TEST_STATUS_VALUES!r}")
