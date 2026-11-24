from typing import Literal

GetRecentlyDisconnectedProductsProductType = Literal['EE', 'TC4']

GET_RECENTLY_DISCONNECTED_PRODUCTS_PRODUCT_TYPE_VALUES: set[GetRecentlyDisconnectedProductsProductType] = { 'EE', 'TC4',  }

def check_get_recently_disconnected_products_product_type(value: str) -> GetRecentlyDisconnectedProductsProductType:
    if value in GET_RECENTLY_DISCONNECTED_PRODUCTS_PRODUCT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_RECENTLY_DISCONNECTED_PRODUCTS_PRODUCT_TYPE_VALUES!r}")
