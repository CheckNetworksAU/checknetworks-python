from typing import Literal

CreateEndUserServiceChangeRequestResponse201ResultAction = Literal['add_service', 'cancel', 'change_plan', 'move_address']

CREATE_END_USER_SERVICE_CHANGE_REQUEST_RESPONSE_201_RESULT_ACTION_VALUES: set[CreateEndUserServiceChangeRequestResponse201ResultAction] = { 'add_service', 'cancel', 'change_plan', 'move_address',  }

def check_create_end_user_service_change_request_response_201_result_action(value: str) -> CreateEndUserServiceChangeRequestResponse201ResultAction:
    if value in CREATE_END_USER_SERVICE_CHANGE_REQUEST_RESPONSE_201_RESULT_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_SERVICE_CHANGE_REQUEST_RESPONSE_201_RESULT_ACTION_VALUES!r}")
