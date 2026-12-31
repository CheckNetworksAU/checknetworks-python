from typing import Literal

CreateEndUserServiceChangeRequestBodyAction = Literal['add_service', 'cancel', 'change_plan', 'move_address']

CREATE_END_USER_SERVICE_CHANGE_REQUEST_BODY_ACTION_VALUES: set[CreateEndUserServiceChangeRequestBodyAction] = { 'add_service', 'cancel', 'change_plan', 'move_address',  }

def check_create_end_user_service_change_request_body_action(value: str) -> CreateEndUserServiceChangeRequestBodyAction:
    if value in CREATE_END_USER_SERVICE_CHANGE_REQUEST_BODY_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_SERVICE_CHANGE_REQUEST_BODY_ACTION_VALUES!r}")
