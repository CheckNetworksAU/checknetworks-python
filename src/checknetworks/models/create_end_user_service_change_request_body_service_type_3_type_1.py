from typing import Literal

CreateEndUserServiceChangeRequestBodyServiceType3Type1 = Literal['internet', 'other', 'phone']

CREATE_END_USER_SERVICE_CHANGE_REQUEST_BODY_SERVICE_TYPE_3_TYPE_1_VALUES: set[CreateEndUserServiceChangeRequestBodyServiceType3Type1] = { 'internet', 'other', 'phone',  }

def check_create_end_user_service_change_request_body_service_type_3_type_1(value: str) -> CreateEndUserServiceChangeRequestBodyServiceType3Type1:
    if value in CREATE_END_USER_SERVICE_CHANGE_REQUEST_BODY_SERVICE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_SERVICE_CHANGE_REQUEST_BODY_SERVICE_TYPE_3_TYPE_1_VALUES!r}")
