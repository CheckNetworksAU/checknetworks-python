from typing import Literal

CreateEndUserServiceChangeRequestBodyServiceType2Type1 = Literal['internet', 'other', 'phone']

CREATE_END_USER_SERVICE_CHANGE_REQUEST_BODY_SERVICE_TYPE_2_TYPE_1_VALUES: set[CreateEndUserServiceChangeRequestBodyServiceType2Type1] = { 'internet', 'other', 'phone',  }

def check_create_end_user_service_change_request_body_service_type_2_type_1(value: str) -> CreateEndUserServiceChangeRequestBodyServiceType2Type1:
    if value in CREATE_END_USER_SERVICE_CHANGE_REQUEST_BODY_SERVICE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_SERVICE_CHANGE_REQUEST_BODY_SERVICE_TYPE_2_TYPE_1_VALUES!r}")
