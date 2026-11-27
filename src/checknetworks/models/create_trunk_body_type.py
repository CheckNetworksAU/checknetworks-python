from typing import Literal

CreateTrunkBodyType = Literal['payg', 'ultimate']

CREATE_TRUNK_BODY_TYPE_VALUES: set[CreateTrunkBodyType] = { 'payg', 'ultimate',  }

def check_create_trunk_body_type(value: str) -> CreateTrunkBodyType:
    if value in CREATE_TRUNK_BODY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_TRUNK_BODY_TYPE_VALUES!r}")
