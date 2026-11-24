from typing import Literal

PostDataServiceHealthResponse202ResultStatus = Literal['pending']

POST_DATA_SERVICE_HEALTH_RESPONSE_202_RESULT_STATUS_VALUES: set[PostDataServiceHealthResponse202ResultStatus] = { 'pending',  }

def check_post_data_service_health_response_202_result_status(value: str) -> PostDataServiceHealthResponse202ResultStatus:
    if value in POST_DATA_SERVICE_HEALTH_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_SERVICE_HEALTH_RESPONSE_202_RESULT_STATUS_VALUES!r}")
