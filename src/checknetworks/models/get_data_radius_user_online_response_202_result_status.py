from typing import Literal

GetDataRadiusUserOnlineResponse202ResultStatus = Literal['Retrieving']

GET_DATA_RADIUS_USER_ONLINE_RESPONSE_202_RESULT_STATUS_VALUES: set[GetDataRadiusUserOnlineResponse202ResultStatus] = { 'Retrieving',  }

def check_get_data_radius_user_online_response_202_result_status(value: str) -> GetDataRadiusUserOnlineResponse202ResultStatus:
    if value in GET_DATA_RADIUS_USER_ONLINE_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_RADIUS_USER_ONLINE_RESPONSE_202_RESULT_STATUS_VALUES!r}")
