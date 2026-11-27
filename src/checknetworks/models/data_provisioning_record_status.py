from typing import Literal

DataProvisioningRecordStatus = Literal['Complete', 'Pending']

DATA_PROVISIONING_RECORD_STATUS_VALUES: set[DataProvisioningRecordStatus] = { 'Complete', 'Pending',  }

def check_data_provisioning_record_status(value: str) -> DataProvisioningRecordStatus:
    if value in DATA_PROVISIONING_RECORD_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_PROVISIONING_RECORD_STATUS_VALUES!r}")
