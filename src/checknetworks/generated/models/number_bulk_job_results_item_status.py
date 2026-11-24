from typing import Literal

NumberBulkJobResultsItemStatus = Literal['done', 'failed', 'skipped']

NUMBER_BULK_JOB_RESULTS_ITEM_STATUS_VALUES: set[NumberBulkJobResultsItemStatus] = { 'done', 'failed', 'skipped',  }

def check_number_bulk_job_results_item_status(value: str) -> NumberBulkJobResultsItemStatus:
    if value in NUMBER_BULK_JOB_RESULTS_ITEM_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_BULK_JOB_RESULTS_ITEM_STATUS_VALUES!r}")
