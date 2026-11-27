from typing import Literal

GetNewTimeSlotsAlternativeTechnology = Literal['Fibre']

GET_NEW_TIME_SLOTS_ALTERNATIVE_TECHNOLOGY_VALUES: set[GetNewTimeSlotsAlternativeTechnology] = { 'Fibre',  }

def check_get_new_time_slots_alternative_technology(value: str) -> GetNewTimeSlotsAlternativeTechnology:
    if value in GET_NEW_TIME_SLOTS_ALTERNATIVE_TECHNOLOGY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_NEW_TIME_SLOTS_ALTERNATIVE_TECHNOLOGY_VALUES!r}")
