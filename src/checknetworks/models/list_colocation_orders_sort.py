from typing import Literal

ListColocationOrdersSort = Literal['-createdAt', '-updatedAt', 'createdAt', 'updatedAt']

LIST_COLOCATION_ORDERS_SORT_VALUES: set[ListColocationOrdersSort] = { '-createdAt', '-updatedAt', 'createdAt', 'updatedAt',  }

def check_list_colocation_orders_sort(value: str) -> ListColocationOrdersSort:
    if value in LIST_COLOCATION_ORDERS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_COLOCATION_ORDERS_SORT_VALUES!r}")
