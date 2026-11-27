from typing import Literal

UpdateTrunkBodyType = Literal['payg', 'ultimate']

UPDATE_TRUNK_BODY_TYPE_VALUES: set[UpdateTrunkBodyType] = { 'payg', 'ultimate',  }

def check_update_trunk_body_type(value: str) -> UpdateTrunkBodyType:
    if value in UPDATE_TRUNK_BODY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_TRUNK_BODY_TYPE_VALUES!r}")
