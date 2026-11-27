from typing import Literal

GetDataServicesSort = Literal['-activatedAt', '-createdAt', '-requestedAt', '-serviceId', 'activatedAt', 'createdAt', 'requestedAt', 'serviceId']

GET_DATA_SERVICES_SORT_VALUES: set[GetDataServicesSort] = { '-activatedAt', '-createdAt', '-requestedAt', '-serviceId', 'activatedAt', 'createdAt', 'requestedAt', 'serviceId',  }

def check_get_data_services_sort(value: str) -> GetDataServicesSort:
    if value in GET_DATA_SERVICES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICES_SORT_VALUES!r}")
