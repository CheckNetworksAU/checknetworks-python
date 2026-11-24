from typing import Literal

PostDataRadiusRealmResponse202ResultStatus = Literal['Pending']

POST_DATA_RADIUS_REALM_RESPONSE_202_RESULT_STATUS_VALUES: set[PostDataRadiusRealmResponse202ResultStatus] = { 'Pending',  }

def check_post_data_radius_realm_response_202_result_status(value: str) -> PostDataRadiusRealmResponse202ResultStatus:
    if value in POST_DATA_RADIUS_REALM_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_RADIUS_REALM_RESPONSE_202_RESULT_STATUS_VALUES!r}")
