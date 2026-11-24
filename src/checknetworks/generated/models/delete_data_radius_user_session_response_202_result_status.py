from typing import Literal

DeleteDataRadiusUserSessionResponse202ResultStatus = Literal['Reset']

DELETE_DATA_RADIUS_USER_SESSION_RESPONSE_202_RESULT_STATUS_VALUES: set[DeleteDataRadiusUserSessionResponse202ResultStatus] = { 'Reset',  }

def check_delete_data_radius_user_session_response_202_result_status(value: str) -> DeleteDataRadiusUserSessionResponse202ResultStatus:
    if value in DELETE_DATA_RADIUS_USER_SESSION_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DELETE_DATA_RADIUS_USER_SESSION_RESPONSE_202_RESULT_STATUS_VALUES!r}")
