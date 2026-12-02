from typing import Literal

PostDataServiceSpeedChangeResponse202ResultType = Literal['Modify']

POST_DATA_SERVICE_SPEED_CHANGE_RESPONSE_202_RESULT_TYPE_VALUES: set[PostDataServiceSpeedChangeResponse202ResultType] = { 'Modify',  }

def check_post_data_service_speed_change_response_202_result_type(value: str) -> PostDataServiceSpeedChangeResponse202ResultType:
    if value in POST_DATA_SERVICE_SPEED_CHANGE_RESPONSE_202_RESULT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_SERVICE_SPEED_CHANGE_RESPONSE_202_RESULT_TYPE_VALUES!r}")
