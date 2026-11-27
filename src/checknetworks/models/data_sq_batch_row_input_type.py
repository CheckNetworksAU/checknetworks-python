from typing import Literal

DataSqBatchRowInputType = Literal['address', 'locId']

DATA_SQ_BATCH_ROW_INPUT_TYPE_VALUES: set[DataSqBatchRowInputType] = { 'address', 'locId',  }

def check_data_sq_batch_row_input_type(value: str) -> DataSqBatchRowInputType:
    if value in DATA_SQ_BATCH_ROW_INPUT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SQ_BATCH_ROW_INPUT_TYPE_VALUES!r}")
