from typing import Literal

GetDataServicesOnline = Literal['false', 'true']

GET_DATA_SERVICES_ONLINE_VALUES: set[GetDataServicesOnline] = { 'false', 'true',  }

def check_get_data_services_online(value: str) -> GetDataServicesOnline:
    if value in GET_DATA_SERVICES_ONLINE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICES_ONLINE_VALUES!r}")
