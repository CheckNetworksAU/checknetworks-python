from typing import Literal

ListNumbersAssigned = Literal['false', 'true']

LIST_NUMBERS_ASSIGNED_VALUES: set[ListNumbersAssigned] = { 'false', 'true',  }

def check_list_numbers_assigned(value: str) -> ListNumbersAssigned:
    if value in LIST_NUMBERS_ASSIGNED_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_NUMBERS_ASSIGNED_VALUES!r}")
