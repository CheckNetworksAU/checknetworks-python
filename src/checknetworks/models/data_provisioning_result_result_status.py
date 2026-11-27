from typing import Literal

DataProvisioningResultResultStatus = Literal['Complete', 'Pending']

DATA_PROVISIONING_RESULT_RESULT_STATUS_VALUES: set[DataProvisioningResultResultStatus] = { 'Complete', 'Pending',  }

def check_data_provisioning_result_result_status(value: str) -> DataProvisioningResultResultStatus:
    if value in DATA_PROVISIONING_RESULT_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_PROVISIONING_RESULT_RESULT_STATUS_VALUES!r}")
