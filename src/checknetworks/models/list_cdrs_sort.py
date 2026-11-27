from typing import Literal

ListCdrsSort = Literal['-cost', '-durationSeconds', '-setupTime', 'cost', 'durationSeconds', 'setupTime']

LIST_CDRS_SORT_VALUES: set[ListCdrsSort] = { '-cost', '-durationSeconds', '-setupTime', 'cost', 'durationSeconds', 'setupTime',  }

def check_list_cdrs_sort(value: str) -> ListCdrsSort:
    if value in LIST_CDRS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_CDRS_SORT_VALUES!r}")
