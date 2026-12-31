from typing import Literal

DataTransferDisputeNetwork = Literal['nbn', 'opticomm']

DATA_TRANSFER_DISPUTE_NETWORK_VALUES: set[DataTransferDisputeNetwork] = { 'nbn', 'opticomm',  }

def check_data_transfer_dispute_network(value: str) -> DataTransferDisputeNetwork:
    if value in DATA_TRANSFER_DISPUTE_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_TRANSFER_DISPUTE_NETWORK_VALUES!r}")
