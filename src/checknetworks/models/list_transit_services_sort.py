from typing import Literal

ListTransitServicesSort = Literal['-createdAt', '-updatedAt', 'createdAt', 'updatedAt']

LIST_TRANSIT_SERVICES_SORT_VALUES: set[ListTransitServicesSort] = { '-createdAt', '-updatedAt', 'createdAt', 'updatedAt',  }

def check_list_transit_services_sort(value: str) -> ListTransitServicesSort:
    if value in LIST_TRANSIT_SERVICES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_TRANSIT_SERVICES_SORT_VALUES!r}")
