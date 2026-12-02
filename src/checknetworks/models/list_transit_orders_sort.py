from typing import Literal

ListTransitOrdersSort = Literal['-createdAt', '-updatedAt', 'createdAt', 'updatedAt']

LIST_TRANSIT_ORDERS_SORT_VALUES: set[ListTransitOrdersSort] = { '-createdAt', '-updatedAt', 'createdAt', 'updatedAt',  }

def check_list_transit_orders_sort(value: str) -> ListTransitOrdersSort:
    if value in LIST_TRANSIT_ORDERS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_TRANSIT_ORDERS_SORT_VALUES!r}")
