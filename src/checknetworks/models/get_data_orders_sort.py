from typing import Literal

GetDataOrdersSort = Literal['-completedAt', '-createdAt', '-updatedAt', 'completedAt', 'createdAt', 'updatedAt']

GET_DATA_ORDERS_SORT_VALUES: set[GetDataOrdersSort] = { '-completedAt', '-createdAt', '-updatedAt', 'completedAt', 'createdAt', 'updatedAt',  }

def check_get_data_orders_sort(value: str) -> GetDataOrdersSort:
    if value in GET_DATA_ORDERS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_ORDERS_SORT_VALUES!r}")
