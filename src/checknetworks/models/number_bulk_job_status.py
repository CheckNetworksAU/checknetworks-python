from typing import Literal

NumberBulkJobStatus = Literal['done', 'running']

NUMBER_BULK_JOB_STATUS_VALUES: set[NumberBulkJobStatus] = { 'done', 'running',  }

def check_number_bulk_job_status(value: str) -> NumberBulkJobStatus:
    if value in NUMBER_BULK_JOB_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_BULK_JOB_STATUS_VALUES!r}")
