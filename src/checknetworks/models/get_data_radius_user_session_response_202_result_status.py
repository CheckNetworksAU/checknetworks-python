from typing import Literal

GetDataRadiusUserSessionResponse202ResultStatus = Literal['Retrieving']

GET_DATA_RADIUS_USER_SESSION_RESPONSE_202_RESULT_STATUS_VALUES: set[GetDataRadiusUserSessionResponse202ResultStatus] = { 'Retrieving',  }

def check_get_data_radius_user_session_response_202_result_status(value: str) -> GetDataRadiusUserSessionResponse202ResultStatus:
    if value in GET_DATA_RADIUS_USER_SESSION_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_RADIUS_USER_SESSION_RESPONSE_202_RESULT_STATUS_VALUES!r}")
