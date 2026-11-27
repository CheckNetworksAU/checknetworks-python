from typing import Literal

PostServiceTestAvcBodyTrafficClass = Literal['TC-1', 'TC-2']

POST_SERVICE_TEST_AVC_BODY_TRAFFIC_CLASS_VALUES: set[PostServiceTestAvcBodyTrafficClass] = { 'TC-1', 'TC-2',  }

def check_post_service_test_avc_body_traffic_class(value: str) -> PostServiceTestAvcBodyTrafficClass:
    if value in POST_SERVICE_TEST_AVC_BODY_TRAFFIC_CLASS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_SERVICE_TEST_AVC_BODY_TRAFFIC_CLASS_VALUES!r}")
