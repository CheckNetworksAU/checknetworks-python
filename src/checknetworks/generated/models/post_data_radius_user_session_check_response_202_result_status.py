from typing import Literal

PostDataRadiusUserSessionCheckResponse202ResultStatus = Literal['Retrieving']

POST_DATA_RADIUS_USER_SESSION_CHECK_RESPONSE_202_RESULT_STATUS_VALUES: set[PostDataRadiusUserSessionCheckResponse202ResultStatus] = { 'Retrieving',  }

def check_post_data_radius_user_session_check_response_202_result_status(value: str) -> PostDataRadiusUserSessionCheckResponse202ResultStatus:
    if value in POST_DATA_RADIUS_USER_SESSION_CHECK_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_RADIUS_USER_SESSION_CHECK_RESPONSE_202_RESULT_STATUS_VALUES!r}")
