from typing import Literal

PostDataServiceDisconnectResponse202ResultStatus = Literal['InProgress', 'Scheduled']

POST_DATA_SERVICE_DISCONNECT_RESPONSE_202_RESULT_STATUS_VALUES: set[PostDataServiceDisconnectResponse202ResultStatus] = { 'InProgress', 'Scheduled',  }

def check_post_data_service_disconnect_response_202_result_status(value: str) -> PostDataServiceDisconnectResponse202ResultStatus:
    if value in POST_DATA_SERVICE_DISCONNECT_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_SERVICE_DISCONNECT_RESPONSE_202_RESULT_STATUS_VALUES!r}")
