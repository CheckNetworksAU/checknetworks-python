from typing import Literal

NumberLookupResultSource = Literal['carrier', 'register']

NUMBER_LOOKUP_RESULT_SOURCE_VALUES: set[NumberLookupResultSource] = { 'carrier', 'register',  }

def check_number_lookup_result_source(value: str) -> NumberLookupResultSource:
    if value in NUMBER_LOOKUP_RESULT_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_LOOKUP_RESULT_SOURCE_VALUES!r}")
