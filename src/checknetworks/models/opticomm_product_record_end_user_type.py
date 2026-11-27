from typing import Literal

OpticommProductRecordEndUserType = Literal['Business', 'Residential']

OPTICOMM_PRODUCT_RECORD_END_USER_TYPE_VALUES: set[OpticommProductRecordEndUserType] = { 'Business', 'Residential',  }

def check_opticomm_product_record_end_user_type(value: str) -> OpticommProductRecordEndUserType:
    if value in OPTICOMM_PRODUCT_RECORD_END_USER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_PRODUCT_RECORD_END_USER_TYPE_VALUES!r}")
