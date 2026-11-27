from typing import Literal

ListNumbersStatus = Literal['active', 'cancelled', 'releasing', 'suspended']

LIST_NUMBERS_STATUS_VALUES: set[ListNumbersStatus] = { 'active', 'cancelled', 'releasing', 'suspended',  }

def check_list_numbers_status(value: str) -> ListNumbersStatus:
    if value in LIST_NUMBERS_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_NUMBERS_STATUS_VALUES!r}")
