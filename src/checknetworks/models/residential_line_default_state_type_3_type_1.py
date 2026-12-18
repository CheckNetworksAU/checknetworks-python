from typing import Literal

ResidentialLineDefaultStateType3Type1 = Literal['ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

RESIDENTIAL_LINE_DEFAULT_STATE_TYPE_3_TYPE_1_VALUES: set[ResidentialLineDefaultStateType3Type1] = { 'ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_residential_line_default_state_type_3_type_1(value: str) -> ResidentialLineDefaultStateType3Type1:
    if value in RESIDENTIAL_LINE_DEFAULT_STATE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RESIDENTIAL_LINE_DEFAULT_STATE_TYPE_3_TYPE_1_VALUES!r}")
