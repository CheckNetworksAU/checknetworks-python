from typing import Literal

DataServiceDetailSessionType0Source = Literal['carrier', 'checknetworks', 'handoff', 'kinetix', 'opticomm']

DATA_SERVICE_DETAIL_SESSION_TYPE_0_SOURCE_VALUES: set[DataServiceDetailSessionType0Source] = { 'carrier', 'checknetworks', 'handoff', 'kinetix', 'opticomm',  }

def check_data_service_detail_session_type_0_source(value: str) -> DataServiceDetailSessionType0Source:
    if value in DATA_SERVICE_DETAIL_SESSION_TYPE_0_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_DETAIL_SESSION_TYPE_0_SOURCE_VALUES!r}")
