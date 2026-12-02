from typing import Literal

PostDataServiceSpeedChangeResponse202ResultStatus = Literal['InProgress']

POST_DATA_SERVICE_SPEED_CHANGE_RESPONSE_202_RESULT_STATUS_VALUES: set[PostDataServiceSpeedChangeResponse202ResultStatus] = { 'InProgress',  }

def check_post_data_service_speed_change_response_202_result_status(value: str) -> PostDataServiceSpeedChangeResponse202ResultStatus:
    if value in POST_DATA_SERVICE_SPEED_CHANGE_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_SERVICE_SPEED_CHANGE_RESPONSE_202_RESULT_STATUS_VALUES!r}")
