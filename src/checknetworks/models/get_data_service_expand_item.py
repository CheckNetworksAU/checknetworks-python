from typing import Literal

GetDataServiceExpandItem = Literal['endUser']

GET_DATA_SERVICE_EXPAND_ITEM_VALUES: set[GetDataServiceExpandItem] = { 'endUser',  }

def check_get_data_service_expand_item(value: str) -> GetDataServiceExpandItem:
    if value in GET_DATA_SERVICE_EXPAND_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICE_EXPAND_ITEM_VALUES!r}")
