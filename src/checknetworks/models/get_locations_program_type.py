from typing import Literal

GetLocationsProgramType = Literal['Fibre Connect', 'Fibre Uplift', 'MDU Fibre Upgrade']

GET_LOCATIONS_PROGRAM_TYPE_VALUES: set[GetLocationsProgramType] = { 'Fibre Connect', 'Fibre Uplift', 'MDU Fibre Upgrade',  }

def check_get_locations_program_type(value: str) -> GetLocationsProgramType:
    if value in GET_LOCATIONS_PROGRAM_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_LOCATIONS_PROGRAM_TYPE_VALUES!r}")
