from typing import Literal

GetActiveProductsProductType = Literal['EE', 'TC4']

GET_ACTIVE_PRODUCTS_PRODUCT_TYPE_VALUES: set[GetActiveProductsProductType] = { 'EE', 'TC4',  }

def check_get_active_products_product_type(value: str) -> GetActiveProductsProductType:
    if value in GET_ACTIVE_PRODUCTS_PRODUCT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACTIVE_PRODUCTS_PRODUCT_TYPE_VALUES!r}")
