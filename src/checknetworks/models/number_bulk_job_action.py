from typing import Literal

NumberBulkJobAction = Literal['emergencyAddress', 'release', 'route']

NUMBER_BULK_JOB_ACTION_VALUES: set[NumberBulkJobAction] = { 'emergencyAddress', 'release', 'route',  }

def check_number_bulk_job_action(value: str) -> NumberBulkJobAction:
    if value in NUMBER_BULK_JOB_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_BULK_JOB_ACTION_VALUES!r}")
