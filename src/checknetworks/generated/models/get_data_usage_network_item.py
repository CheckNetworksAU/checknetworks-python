from typing import Literal

GetDataUsageNetworkItem = Literal['nbn', 'opticomm']

GET_DATA_USAGE_NETWORK_ITEM_VALUES: set[GetDataUsageNetworkItem] = { 'nbn', 'opticomm',  }

def check_get_data_usage_network_item(value: str) -> GetDataUsageNetworkItem:
    if value in GET_DATA_USAGE_NETWORK_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_USAGE_NETWORK_ITEM_VALUES!r}")
