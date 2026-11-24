from typing import Literal

GetDataServicesNetworkItem = Literal['nbn', 'opticomm']

GET_DATA_SERVICES_NETWORK_ITEM_VALUES: set[GetDataServicesNetworkItem] = { 'nbn', 'opticomm',  }

def check_get_data_services_network_item(value: str) -> GetDataServicesNetworkItem:
    if value in GET_DATA_SERVICES_NETWORK_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICES_NETWORK_ITEM_VALUES!r}")
