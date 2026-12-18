from typing import Literal

UpdateResidentialLineBodyDefaultStateType1 = Literal['ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

UPDATE_RESIDENTIAL_LINE_BODY_DEFAULT_STATE_TYPE_1_VALUES: set[UpdateResidentialLineBodyDefaultStateType1] = { 'ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_update_residential_line_body_default_state_type_1(value: str) -> UpdateResidentialLineBodyDefaultStateType1:
    if value in UPDATE_RESIDENTIAL_LINE_BODY_DEFAULT_STATE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_RESIDENTIAL_LINE_BODY_DEFAULT_STATE_TYPE_1_VALUES!r}")
