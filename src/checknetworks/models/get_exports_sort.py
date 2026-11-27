from typing import Literal

GetExportsSort = Literal['-createdAt', 'createdAt']

GET_EXPORTS_SORT_VALUES: set[GetExportsSort] = { '-createdAt', 'createdAt',  }

def check_get_exports_sort(value: str) -> GetExportsSort:
    if value in GET_EXPORTS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_EXPORTS_SORT_VALUES!r}")
