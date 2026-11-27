from typing import Literal

PostServiceTestAvcBodyResyncType = Literal['No Resync', 'Normal', 'Robust']

POST_SERVICE_TEST_AVC_BODY_RESYNC_TYPE_VALUES: set[PostServiceTestAvcBodyResyncType] = { 'No Resync', 'Normal', 'Robust',  }

def check_post_service_test_avc_body_resync_type(value: str) -> PostServiceTestAvcBodyResyncType:
    if value in POST_SERVICE_TEST_AVC_BODY_RESYNC_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_SERVICE_TEST_AVC_BODY_RESYNC_TYPE_VALUES!r}")
