from typing import Literal

PostDataServiceDisconnectResponse202ResultType = Literal['Disconnect']

POST_DATA_SERVICE_DISCONNECT_RESPONSE_202_RESULT_TYPE_VALUES: set[PostDataServiceDisconnectResponse202ResultType] = { 'Disconnect',  }

def check_post_data_service_disconnect_response_202_result_type(value: str) -> PostDataServiceDisconnectResponse202ResultType:
    if value in POST_DATA_SERVICE_DISCONNECT_RESPONSE_202_RESULT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_SERVICE_DISCONNECT_RESPONSE_202_RESULT_TYPE_VALUES!r}")
