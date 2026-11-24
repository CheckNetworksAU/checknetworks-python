from typing import Literal

DataSqBatchRowQualificationType0Network = Literal['nbn', 'opticomm']

DATA_SQ_BATCH_ROW_QUALIFICATION_TYPE_0_NETWORK_VALUES: set[DataSqBatchRowQualificationType0Network] = { 'nbn', 'opticomm',  }

def check_data_sq_batch_row_qualification_type_0_network(value: str) -> DataSqBatchRowQualificationType0Network:
    if value in DATA_SQ_BATCH_ROW_QUALIFICATION_TYPE_0_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SQ_BATCH_ROW_QUALIFICATION_TYPE_0_NETWORK_VALUES!r}")
