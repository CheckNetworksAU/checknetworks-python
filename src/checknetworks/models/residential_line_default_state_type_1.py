from typing import Literal

ResidentialLineDefaultStateType1 = Literal['ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

RESIDENTIAL_LINE_DEFAULT_STATE_TYPE_1_VALUES: set[ResidentialLineDefaultStateType1] = { 'ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_residential_line_default_state_type_1(value: str) -> ResidentialLineDefaultStateType1:
    if value in RESIDENTIAL_LINE_DEFAULT_STATE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RESIDENTIAL_LINE_DEFAULT_STATE_TYPE_1_VALUES!r}")
