from typing import Literal

PostDataServiceSessionsRefreshResponse202ResultStatus = Literal['Requested']

POST_DATA_SERVICE_SESSIONS_REFRESH_RESPONSE_202_RESULT_STATUS_VALUES: set[PostDataServiceSessionsRefreshResponse202ResultStatus] = { 'Requested',  }

def check_post_data_service_sessions_refresh_response_202_result_status(value: str) -> PostDataServiceSessionsRefreshResponse202ResultStatus:
    if value in POST_DATA_SERVICE_SESSIONS_REFRESH_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_SERVICE_SESSIONS_REFRESH_RESPONSE_202_RESULT_STATUS_VALUES!r}")
