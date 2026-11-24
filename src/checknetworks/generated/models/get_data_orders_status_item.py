from typing import Literal

GetDataOrdersStatusItem = Literal['completed', 'failed', 'inprogress', 'open']

GET_DATA_ORDERS_STATUS_ITEM_VALUES: set[GetDataOrdersStatusItem] = { 'completed', 'failed', 'inprogress', 'open',  }

def check_get_data_orders_status_item(value: str) -> GetDataOrdersStatusItem:
    if value in GET_DATA_ORDERS_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_ORDERS_STATUS_ITEM_VALUES!r}")
