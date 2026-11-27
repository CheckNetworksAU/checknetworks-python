from typing import Literal

UpdateEndUserBodyType = Literal['business', 'residential']

UPDATE_END_USER_BODY_TYPE_VALUES: set[UpdateEndUserBodyType] = { 'business', 'residential',  }

def check_update_end_user_body_type(value: str) -> UpdateEndUserBodyType:
    if value in UPDATE_END_USER_BODY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_END_USER_BODY_TYPE_VALUES!r}")
