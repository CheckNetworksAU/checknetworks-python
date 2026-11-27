from typing import Literal

GetDataRadiusUserSessionResponse202ResultSource = Literal['opticomm']

GET_DATA_RADIUS_USER_SESSION_RESPONSE_202_RESULT_SOURCE_VALUES: set[GetDataRadiusUserSessionResponse202ResultSource] = { 'opticomm',  }

def check_get_data_radius_user_session_response_202_result_source(value: str) -> GetDataRadiusUserSessionResponse202ResultSource:
    if value in GET_DATA_RADIUS_USER_SESSION_RESPONSE_202_RESULT_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_RADIUS_USER_SESSION_RESPONSE_202_RESULT_SOURCE_VALUES!r}")
