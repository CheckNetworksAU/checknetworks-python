from typing import Literal

ListNumbersSort = Literal['-createdAt', '-number', 'createdAt', 'number']

LIST_NUMBERS_SORT_VALUES: set[ListNumbersSort] = { '-createdAt', '-number', 'createdAt', 'number',  }

def check_list_numbers_sort(value: str) -> ListNumbersSort:
    if value in LIST_NUMBERS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_NUMBERS_SORT_VALUES!r}")
