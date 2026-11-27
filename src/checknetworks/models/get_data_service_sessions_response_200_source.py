from typing import Literal

GetDataServiceSessionsResponse200Source = Literal['checknetworks', 'opticomm']

GET_DATA_SERVICE_SESSIONS_RESPONSE_200_SOURCE_VALUES: set[GetDataServiceSessionsResponse200Source] = { 'checknetworks', 'opticomm',  }

def check_get_data_service_sessions_response_200_source(value: str) -> GetDataServiceSessionsResponse200Source:
    if value in GET_DATA_SERVICE_SESSIONS_RESPONSE_200_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICE_SESSIONS_RESPONSE_200_SOURCE_VALUES!r}")
