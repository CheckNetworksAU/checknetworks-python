from typing import Literal

GetDataOrdersNetworkItem = Literal['nbn', 'opticomm']

GET_DATA_ORDERS_NETWORK_ITEM_VALUES: set[GetDataOrdersNetworkItem] = { 'nbn', 'opticomm',  }

def check_get_data_orders_network_item(value: str) -> GetDataOrdersNetworkItem:
    if value in GET_DATA_ORDERS_NETWORK_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_ORDERS_NETWORK_ITEM_VALUES!r}")
