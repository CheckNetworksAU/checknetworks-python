from typing import Literal

CreateNumberOriginationRequestBodyType = Literal['block', 'externalOrigination']

CREATE_NUMBER_ORIGINATION_REQUEST_BODY_TYPE_VALUES: set[CreateNumberOriginationRequestBodyType] = { 'block', 'externalOrigination',  }

def check_create_number_origination_request_body_type(value: str) -> CreateNumberOriginationRequestBodyType:
    if value in CREATE_NUMBER_ORIGINATION_REQUEST_BODY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_NUMBER_ORIGINATION_REQUEST_BODY_TYPE_VALUES!r}")
