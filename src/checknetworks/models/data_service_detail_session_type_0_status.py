from typing import Literal

DataServiceDetailSessionType0Status = Literal['Available', 'NotOnOurRadius', 'OnRequest', 'Unavailable']

DATA_SERVICE_DETAIL_SESSION_TYPE_0_STATUS_VALUES: set[DataServiceDetailSessionType0Status] = { 'Available', 'NotOnOurRadius', 'OnRequest', 'Unavailable',  }

def check_data_service_detail_session_type_0_status(value: str) -> DataServiceDetailSessionType0Status:
    if value in DATA_SERVICE_DETAIL_SESSION_TYPE_0_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_DETAIL_SESSION_TYPE_0_STATUS_VALUES!r}")
