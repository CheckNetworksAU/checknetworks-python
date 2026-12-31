from typing import Literal

DataTransferDisputeStatus = Literal['awaitingResponse', 'expired', 'invalid', 'raised', 'rejected', 'reversed', 'reversing', 'withdrawn']

DATA_TRANSFER_DISPUTE_STATUS_VALUES: set[DataTransferDisputeStatus] = { 'awaitingResponse', 'expired', 'invalid', 'raised', 'rejected', 'reversed', 'reversing', 'withdrawn',  }

def check_data_transfer_dispute_status(value: str) -> DataTransferDisputeStatus:
    if value in DATA_TRANSFER_DISPUTE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_TRANSFER_DISPUTE_STATUS_VALUES!r}")
