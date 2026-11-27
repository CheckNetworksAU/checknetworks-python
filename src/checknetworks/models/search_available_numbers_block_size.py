from typing import Literal

SearchAvailableNumbersBlockSize = Literal[1, 10, 100]

SEARCH_AVAILABLE_NUMBERS_BLOCK_SIZE_VALUES: set[SearchAvailableNumbersBlockSize] = { 1, 10, 100,  }

def check_search_available_numbers_block_size(value: int) -> SearchAvailableNumbersBlockSize:
    if value in SEARCH_AVAILABLE_NUMBERS_BLOCK_SIZE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SEARCH_AVAILABLE_NUMBERS_BLOCK_SIZE_VALUES!r}")
