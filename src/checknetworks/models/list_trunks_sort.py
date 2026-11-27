from typing import Literal

ListTrunksSort = Literal['-createdAt', '-name', 'createdAt', 'name']

LIST_TRUNKS_SORT_VALUES: set[ListTrunksSort] = { '-createdAt', '-name', 'createdAt', 'name',  }

def check_list_trunks_sort(value: str) -> ListTrunksSort:
    if value in LIST_TRUNKS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_TRUNKS_SORT_VALUES!r}")
