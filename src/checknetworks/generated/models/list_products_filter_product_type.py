from typing import Literal

ListProductsFilterProductType = Literal['EE', 'TC1', 'TC2', 'TC4']

LIST_PRODUCTS_FILTER_PRODUCT_TYPE_VALUES: set[ListProductsFilterProductType] = { 'EE', 'TC1', 'TC2', 'TC4',  }

def check_list_products_filter_product_type(value: str) -> ListProductsFilterProductType:
    if value in LIST_PRODUCTS_FILTER_PRODUCT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PRODUCTS_FILTER_PRODUCT_TYPE_VALUES!r}")
