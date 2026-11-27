from typing import Literal

PostServiceTestAvcBodyTechnology = Literal['EEAS', 'NCAS', 'NFAS', 'NHAS', 'NSAS', 'NWAS']

POST_SERVICE_TEST_AVC_BODY_TECHNOLOGY_VALUES: set[PostServiceTestAvcBodyTechnology] = { 'EEAS', 'NCAS', 'NFAS', 'NHAS', 'NSAS', 'NWAS',  }

def check_post_service_test_avc_body_technology(value: str) -> PostServiceTestAvcBodyTechnology:
    if value in POST_SERVICE_TEST_AVC_BODY_TECHNOLOGY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_SERVICE_TEST_AVC_BODY_TECHNOLOGY_VALUES!r}")
