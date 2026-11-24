from typing import Literal

PostOpticommServiceTestBodyServiceRefType = Literal['OAC']

POST_OPTICOMM_SERVICE_TEST_BODY_SERVICE_REF_TYPE_VALUES: set[PostOpticommServiceTestBodyServiceRefType] = { 'OAC',  }

def check_post_opticomm_service_test_body_service_ref_type(value: str) -> PostOpticommServiceTestBodyServiceRefType:
    if value in POST_OPTICOMM_SERVICE_TEST_BODY_SERVICE_REF_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_OPTICOMM_SERVICE_TEST_BODY_SERVICE_REF_TYPE_VALUES!r}")
