from typing import Literal

GetDataDelayedOrdersSort = Literal['-createdAt', '-submitDateTime', 'createdAt', 'submitDateTime']

GET_DATA_DELAYED_ORDERS_SORT_VALUES: set[GetDataDelayedOrdersSort] = { '-createdAt', '-submitDateTime', 'createdAt', 'submitDateTime',  }

def check_get_data_delayed_orders_sort(value: str) -> GetDataDelayedOrdersSort:
    if value in GET_DATA_DELAYED_ORDERS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_DELAYED_ORDERS_SORT_VALUES!r}")
