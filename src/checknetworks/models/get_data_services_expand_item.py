from typing import Literal

GetDataServicesExpandItem = Literal['endUser']

GET_DATA_SERVICES_EXPAND_ITEM_VALUES: set[GetDataServicesExpandItem] = { 'endUser',  }

def check_get_data_services_expand_item(value: str) -> GetDataServicesExpandItem:
    if value in GET_DATA_SERVICES_EXPAND_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICES_EXPAND_ITEM_VALUES!r}")
