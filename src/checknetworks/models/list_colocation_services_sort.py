from typing import Literal

ListColocationServicesSort = Literal['-createdAt', '-updatedAt', 'createdAt', 'updatedAt']

LIST_COLOCATION_SERVICES_SORT_VALUES: set[ListColocationServicesSort] = { '-createdAt', '-updatedAt', 'createdAt', 'updatedAt',  }

def check_list_colocation_services_sort(value: str) -> ListColocationServicesSort:
    if value in LIST_COLOCATION_SERVICES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_COLOCATION_SERVICES_SORT_VALUES!r}")
