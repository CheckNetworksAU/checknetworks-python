from typing import Literal

GetDataOrdersTypeItem = Literal['connect', 'disconnect', 'modify']

GET_DATA_ORDERS_TYPE_ITEM_VALUES: set[GetDataOrdersTypeItem] = { 'connect', 'disconnect', 'modify',  }

def check_get_data_orders_type_item(value: str) -> GetDataOrdersTypeItem:
    if value in GET_DATA_ORDERS_TYPE_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_ORDERS_TYPE_ITEM_VALUES!r}")
