from typing import Literal

PostDataServiceIpv4BodyType = Literal['cgnat', 'dynamic', 'static']

POST_DATA_SERVICE_IPV_4_BODY_TYPE_VALUES: set[PostDataServiceIpv4BodyType] = { 'cgnat', 'dynamic', 'static',  }

def check_post_data_service_ipv_4_body_type(value: str) -> PostDataServiceIpv4BodyType:
    if value in POST_DATA_SERVICE_IPV_4_BODY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_SERVICE_IPV_4_BODY_TYPE_VALUES!r}")
