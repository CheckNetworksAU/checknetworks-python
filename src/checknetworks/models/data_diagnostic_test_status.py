from typing import Literal

DataDiagnosticTestStatus = Literal['accepted', 'cancelled', 'completed', 'in_progress', 'rejected']

DATA_DIAGNOSTIC_TEST_STATUS_VALUES: set[DataDiagnosticTestStatus] = { 'accepted', 'cancelled', 'completed', 'in_progress', 'rejected',  }

def check_data_diagnostic_test_status(value: str) -> DataDiagnosticTestStatus:
    if value in DATA_DIAGNOSTIC_TEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_DIAGNOSTIC_TEST_STATUS_VALUES!r}")
