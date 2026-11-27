from typing import Literal

PostOpticommServiceHealthBodySpecificationType = Literal['Service Health Template']

POST_OPTICOMM_SERVICE_HEALTH_BODY_SPECIFICATION_TYPE_VALUES: set[PostOpticommServiceHealthBodySpecificationType] = { 'Service Health Template',  }

def check_post_opticomm_service_health_body_specification_type(value: str) -> PostOpticommServiceHealthBodySpecificationType:
    if value in POST_OPTICOMM_SERVICE_HEALTH_BODY_SPECIFICATION_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_OPTICOMM_SERVICE_HEALTH_BODY_SPECIFICATION_TYPE_VALUES!r}")
