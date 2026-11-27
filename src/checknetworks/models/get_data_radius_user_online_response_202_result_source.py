from typing import Literal

GetDataRadiusUserOnlineResponse202ResultSource = Literal['opticomm']

GET_DATA_RADIUS_USER_ONLINE_RESPONSE_202_RESULT_SOURCE_VALUES: set[GetDataRadiusUserOnlineResponse202ResultSource] = { 'opticomm',  }

def check_get_data_radius_user_online_response_202_result_source(value: str) -> GetDataRadiusUserOnlineResponse202ResultSource:
    if value in GET_DATA_RADIUS_USER_ONLINE_RESPONSE_202_RESULT_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_RADIUS_USER_ONLINE_RESPONSE_202_RESULT_SOURCE_VALUES!r}")
