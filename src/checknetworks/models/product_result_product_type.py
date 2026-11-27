from typing import Literal

ProductResultProductType = Literal['EE', 'TC1', 'TC2', 'TC4']

PRODUCT_RESULT_PRODUCT_TYPE_VALUES: set[ProductResultProductType] = { 'EE', 'TC1', 'TC2', 'TC4',  }

def check_product_result_product_type(value: str) -> ProductResultProductType:
    if value in PRODUCT_RESULT_PRODUCT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_RESULT_PRODUCT_TYPE_VALUES!r}")
