from typing import Literal

ServiceTestRelatedServiceType = Literal['AVC', 'NNL', 'OVC']

SERVICE_TEST_RELATED_SERVICE_TYPE_VALUES: set[ServiceTestRelatedServiceType] = { 'AVC', 'NNL', 'OVC',  }

def check_service_test_related_service_type(value: str) -> ServiceTestRelatedServiceType:
    if value in SERVICE_TEST_RELATED_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_TEST_RELATED_SERVICE_TYPE_VALUES!r}")
