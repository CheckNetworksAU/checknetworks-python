from typing import Literal

GetDataOrdersExpandItem = Literal['service']

GET_DATA_ORDERS_EXPAND_ITEM_VALUES: set[GetDataOrdersExpandItem] = { 'service',  }

def check_get_data_orders_expand_item(value: str) -> GetDataOrdersExpandItem:
    if value in GET_DATA_ORDERS_EXPAND_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_ORDERS_EXPAND_ITEM_VALUES!r}")
