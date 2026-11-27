from typing import Literal

ServiceReferenceType = Literal['AVC', 'NNL']

SERVICE_REFERENCE_TYPE_VALUES: set[ServiceReferenceType] = { 'AVC', 'NNL',  }

def check_service_reference_type(value: str) -> ServiceReferenceType:
    if value in SERVICE_REFERENCE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_REFERENCE_TYPE_VALUES!r}")
