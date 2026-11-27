from typing import Literal

PostDataRadiusUserSessionCheckResponse202ResultSource = Literal['opticomm']

POST_DATA_RADIUS_USER_SESSION_CHECK_RESPONSE_202_RESULT_SOURCE_VALUES: set[PostDataRadiusUserSessionCheckResponse202ResultSource] = { 'opticomm',  }

def check_post_data_radius_user_session_check_response_202_result_source(value: str) -> PostDataRadiusUserSessionCheckResponse202ResultSource:
    if value in POST_DATA_RADIUS_USER_SESSION_CHECK_RESPONSE_202_RESULT_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_RADIUS_USER_SESSION_CHECK_RESPONSE_202_RESULT_SOURCE_VALUES!r}")
