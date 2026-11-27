from typing import Literal

GetProductsProductType = Literal['EE', 'TC4']

GET_PRODUCTS_PRODUCT_TYPE_VALUES: set[GetProductsProductType] = { 'EE', 'TC4',  }

def check_get_products_product_type(value: str) -> GetProductsProductType:
    if value in GET_PRODUCTS_PRODUCT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_PRODUCTS_PRODUCT_TYPE_VALUES!r}")
