from typing import Literal

DataTransferDisputeOutcomeType3Type1 = Literal['confirmed', 'deemed', 'rejected']

DATA_TRANSFER_DISPUTE_OUTCOME_TYPE_3_TYPE_1_VALUES: set[DataTransferDisputeOutcomeType3Type1] = { 'confirmed', 'deemed', 'rejected',  }

def check_data_transfer_dispute_outcome_type_3_type_1(value: str) -> DataTransferDisputeOutcomeType3Type1:
    if value in DATA_TRANSFER_DISPUTE_OUTCOME_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_TRANSFER_DISPUTE_OUTCOME_TYPE_3_TYPE_1_VALUES!r}")
