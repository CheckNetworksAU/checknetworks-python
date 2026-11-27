from typing import Literal

PostServiceTestOvcBodyClassOfService = Literal['HIGH', 'MEDIUM']

POST_SERVICE_TEST_OVC_BODY_CLASS_OF_SERVICE_VALUES: set[PostServiceTestOvcBodyClassOfService] = { 'HIGH', 'MEDIUM',  }

def check_post_service_test_ovc_body_class_of_service(value: str) -> PostServiceTestOvcBodyClassOfService:
    if value in POST_SERVICE_TEST_OVC_BODY_CLASS_OF_SERVICE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_SERVICE_TEST_OVC_BODY_CLASS_OF_SERVICE_VALUES!r}")
