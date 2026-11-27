from typing import Literal

GetRecentlyDisconnectedProductsTechType = Literal['EEAS', 'NCAS', 'NFAS', 'NHAS', 'NSAS', 'NWAS']

GET_RECENTLY_DISCONNECTED_PRODUCTS_TECH_TYPE_VALUES: set[GetRecentlyDisconnectedProductsTechType] = { 'EEAS', 'NCAS', 'NFAS', 'NHAS', 'NSAS', 'NWAS',  }

def check_get_recently_disconnected_products_tech_type(value: str) -> GetRecentlyDisconnectedProductsTechType:
    if value in GET_RECENTLY_DISCONNECTED_PRODUCTS_TECH_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_RECENTLY_DISCONNECTED_PRODUCTS_TECH_TYPE_VALUES!r}")
