from typing import Literal

ServiceTestType = Literal['serviceTestPulse']

SERVICE_TEST_TYPE_VALUES: set[ServiceTestType] = { 'serviceTestPulse',  }

def check_service_test_type(value: str) -> ServiceTestType:
    if value in SERVICE_TEST_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_TEST_TYPE_VALUES!r}")
