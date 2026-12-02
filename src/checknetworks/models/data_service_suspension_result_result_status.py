from typing import Literal

DataServiceSuspensionResultResultStatus = Literal['Cancelled', 'Live', 'Suspended']

DATA_SERVICE_SUSPENSION_RESULT_RESULT_STATUS_VALUES: set[DataServiceSuspensionResultResultStatus] = { 'Cancelled', 'Live', 'Suspended',  }

def check_data_service_suspension_result_result_status(value: str) -> DataServiceSuspensionResultResultStatus:
    if value in DATA_SERVICE_SUSPENSION_RESULT_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_SUSPENSION_RESULT_RESULT_STATUS_VALUES!r}")
