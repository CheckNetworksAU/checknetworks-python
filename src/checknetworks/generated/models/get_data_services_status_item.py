from typing import Literal

GetDataServicesStatusItem = Literal['cancelled', 'live', 'suspended']

GET_DATA_SERVICES_STATUS_ITEM_VALUES: set[GetDataServicesStatusItem] = { 'cancelled', 'live', 'suspended',  }

def check_get_data_services_status_item(value: str) -> GetDataServicesStatusItem:
    if value in GET_DATA_SERVICES_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICES_STATUS_ITEM_VALUES!r}")
