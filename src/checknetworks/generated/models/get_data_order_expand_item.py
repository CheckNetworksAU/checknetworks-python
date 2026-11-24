from typing import Literal

GetDataOrderExpandItem = Literal['service']

GET_DATA_ORDER_EXPAND_ITEM_VALUES: set[GetDataOrderExpandItem] = { 'service',  }

def check_get_data_order_expand_item(value: str) -> GetDataOrderExpandItem:
    if value in GET_DATA_ORDER_EXPAND_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_ORDER_EXPAND_ITEM_VALUES!r}")
