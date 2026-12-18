from typing import Literal

CreateTrunkBodyDefaultStateType2Type1 = Literal['ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

CREATE_TRUNK_BODY_DEFAULT_STATE_TYPE_2_TYPE_1_VALUES: set[CreateTrunkBodyDefaultStateType2Type1] = { 'ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_create_trunk_body_default_state_type_2_type_1(value: str) -> CreateTrunkBodyDefaultStateType2Type1:
    if value in CREATE_TRUNK_BODY_DEFAULT_STATE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_TRUNK_BODY_DEFAULT_STATE_TYPE_2_TYPE_1_VALUES!r}")
