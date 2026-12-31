from typing import Literal

SearchAvailableNumbersType = Literal['fixed', 'local_rate_1300', 'mobile', 'nz_0800', 'nz_geographic', 'nz_mobile', 'toll_free_1800']

SEARCH_AVAILABLE_NUMBERS_TYPE_VALUES: set[SearchAvailableNumbersType] = { 'fixed', 'local_rate_1300', 'mobile', 'nz_0800', 'nz_geographic', 'nz_mobile', 'toll_free_1800',  }

def check_search_available_numbers_type(value: str) -> SearchAvailableNumbersType:
    if value in SEARCH_AVAILABLE_NUMBERS_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SEARCH_AVAILABLE_NUMBERS_TYPE_VALUES!r}")
