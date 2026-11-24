from typing import Literal

ServiceTypeProductType = Literal['EE', 'TC4']

SERVICE_TYPE_PRODUCT_TYPE_VALUES: set[ServiceTypeProductType] = { 'EE', 'TC4',  }

def check_service_type_product_type(value: str) -> ServiceTypeProductType:
    if value in SERVICE_TYPE_PRODUCT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_TYPE_PRODUCT_TYPE_VALUES!r}")
