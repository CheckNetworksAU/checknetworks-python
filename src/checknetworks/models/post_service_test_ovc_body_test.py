from typing import Literal

PostServiceTestOvcBodyTest = Literal['EE BTD Status', 'EE Loopback', 'EE NPT Statistical', 'EE UNI-E Port Reset', 'EE UNI-E Status']

POST_SERVICE_TEST_OVC_BODY_TEST_VALUES: set[PostServiceTestOvcBodyTest] = { 'EE BTD Status', 'EE Loopback', 'EE NPT Statistical', 'EE UNI-E Port Reset', 'EE UNI-E Status',  }

def check_post_service_test_ovc_body_test(value: str) -> PostServiceTestOvcBodyTest:
    if value in POST_SERVICE_TEST_OVC_BODY_TEST_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_SERVICE_TEST_OVC_BODY_TEST_VALUES!r}")
