from typing import Literal

DataTransferDisputeOutcomeType1 = Literal['confirmed', 'deemed', 'rejected']

DATA_TRANSFER_DISPUTE_OUTCOME_TYPE_1_VALUES: set[DataTransferDisputeOutcomeType1] = { 'confirmed', 'deemed', 'rejected',  }

def check_data_transfer_dispute_outcome_type_1(value: str) -> DataTransferDisputeOutcomeType1:
    if value in DATA_TRANSFER_DISPUTE_OUTCOME_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_TRANSFER_DISPUTE_OUTCOME_TYPE_1_VALUES!r}")
