from typing import Literal

GetDataRadiusRealmResponse200ResultStatus = Literal['Active', 'Approved', 'Pending', 'Rejected']

GET_DATA_RADIUS_REALM_RESPONSE_200_RESULT_STATUS_VALUES: set[GetDataRadiusRealmResponse200ResultStatus] = { 'Active', 'Approved', 'Pending', 'Rejected',  }

def check_get_data_radius_realm_response_200_result_status(value: str) -> GetDataRadiusRealmResponse200ResultStatus:
    if value in GET_DATA_RADIUS_REALM_RESPONSE_200_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_RADIUS_REALM_RESPONSE_200_RESULT_STATUS_VALUES!r}")
