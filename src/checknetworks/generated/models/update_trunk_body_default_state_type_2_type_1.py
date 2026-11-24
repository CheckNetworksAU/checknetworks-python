from typing import Literal

UpdateTrunkBodyDefaultStateType2Type1 = Literal['ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

UPDATE_TRUNK_BODY_DEFAULT_STATE_TYPE_2_TYPE_1_VALUES: set[UpdateTrunkBodyDefaultStateType2Type1] = { 'ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_update_trunk_body_default_state_type_2_type_1(value: str) -> UpdateTrunkBodyDefaultStateType2Type1:
    if value in UPDATE_TRUNK_BODY_DEFAULT_STATE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_TRUNK_BODY_DEFAULT_STATE_TYPE_2_TYPE_1_VALUES!r}")
