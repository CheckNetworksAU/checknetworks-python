from typing import Literal

ProductEndUserType = Literal['Business', 'Residential', 'Unknown']

PRODUCT_END_USER_TYPE_VALUES: set[ProductEndUserType] = { 'Business', 'Residential', 'Unknown',  }

def check_product_end_user_type(value: str) -> ProductEndUserType:
    if value in PRODUCT_END_USER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_END_USER_TYPE_VALUES!r}")
