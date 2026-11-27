from typing import Literal

CreateEndUserBodyType = Literal['business', 'residential']

CREATE_END_USER_BODY_TYPE_VALUES: set[CreateEndUserBodyType] = { 'business', 'residential',  }

def check_create_end_user_body_type(value: str) -> CreateEndUserBodyType:
    if value in CREATE_END_USER_BODY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_BODY_TYPE_VALUES!r}")
