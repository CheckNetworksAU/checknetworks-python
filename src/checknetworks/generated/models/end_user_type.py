from typing import Literal

EndUserType = Literal['business', 'residential']

END_USER_TYPE_VALUES: set[EndUserType] = { 'business', 'residential',  }

def check_end_user_type(value: str) -> EndUserType:
    if value in END_USER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_TYPE_VALUES!r}")
