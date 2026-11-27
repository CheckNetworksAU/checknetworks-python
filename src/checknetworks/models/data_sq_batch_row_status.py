from typing import Literal

DataSqBatchRowStatus = Literal['failed', 'not_serviceable', 'pending', 'serviceable', 'unresolved']

DATA_SQ_BATCH_ROW_STATUS_VALUES: set[DataSqBatchRowStatus] = { 'failed', 'not_serviceable', 'pending', 'serviceable', 'unresolved',  }

def check_data_sq_batch_row_status(value: str) -> DataSqBatchRowStatus:
    if value in DATA_SQ_BATCH_ROW_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SQ_BATCH_ROW_STATUS_VALUES!r}")
