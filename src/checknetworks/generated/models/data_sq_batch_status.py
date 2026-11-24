from typing import Literal

DataSqBatchStatus = Literal['completed', 'pending', 'processing']

DATA_SQ_BATCH_STATUS_VALUES: set[DataSqBatchStatus] = { 'completed', 'pending', 'processing',  }

def check_data_sq_batch_status(value: str) -> DataSqBatchStatus:
    if value in DATA_SQ_BATCH_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SQ_BATCH_STATUS_VALUES!r}")
