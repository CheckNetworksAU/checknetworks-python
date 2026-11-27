from typing import Literal

ProductInstanceReferenceProductType = Literal['EE', 'TC4']

PRODUCT_INSTANCE_REFERENCE_PRODUCT_TYPE_VALUES: set[ProductInstanceReferenceProductType] = { 'EE', 'TC4',  }

def check_product_instance_reference_product_type(value: str) -> ProductInstanceReferenceProductType:
    if value in PRODUCT_INSTANCE_REFERENCE_PRODUCT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_INSTANCE_REFERENCE_PRODUCT_TYPE_VALUES!r}")
