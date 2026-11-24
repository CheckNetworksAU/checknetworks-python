from typing import Literal

GetInProgressProductsProductType = Literal['EE', 'TC4']

GET_IN_PROGRESS_PRODUCTS_PRODUCT_TYPE_VALUES: set[GetInProgressProductsProductType] = { 'EE', 'TC4',  }

def check_get_in_progress_products_product_type(value: str) -> GetInProgressProductsProductType:
    if value in GET_IN_PROGRESS_PRODUCTS_PRODUCT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_IN_PROGRESS_PRODUCTS_PRODUCT_TYPE_VALUES!r}")
