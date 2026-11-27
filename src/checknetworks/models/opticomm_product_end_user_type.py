from typing import Literal

OpticommProductEndUserType = Literal['Business', 'Residential']

OPTICOMM_PRODUCT_END_USER_TYPE_VALUES: set[OpticommProductEndUserType] = { 'Business', 'Residential',  }

def check_opticomm_product_end_user_type(value: str) -> OpticommProductEndUserType:
    if value in OPTICOMM_PRODUCT_END_USER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_PRODUCT_END_USER_TYPE_VALUES!r}")
