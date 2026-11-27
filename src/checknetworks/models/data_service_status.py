from typing import Literal

DataServiceStatus = Literal['Cancelled', 'Live', 'Suspended']

DATA_SERVICE_STATUS_VALUES: set[DataServiceStatus] = { 'Cancelled', 'Live', 'Suspended',  }

def check_data_service_status(value: str) -> DataServiceStatus:
    if value in DATA_SERVICE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_STATUS_VALUES!r}")
