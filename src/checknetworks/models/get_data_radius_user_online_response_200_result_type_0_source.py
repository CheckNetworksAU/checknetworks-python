from typing import Literal

GetDataRadiusUserOnlineResponse200ResultType0Source = Literal['checknetworks', 'kinetix', 'opticomm']

GET_DATA_RADIUS_USER_ONLINE_RESPONSE_200_RESULT_TYPE_0_SOURCE_VALUES: set[GetDataRadiusUserOnlineResponse200ResultType0Source] = { 'checknetworks', 'kinetix', 'opticomm',  }

def check_get_data_radius_user_online_response_200_result_type_0_source(value: str) -> GetDataRadiusUserOnlineResponse200ResultType0Source:
    if value in GET_DATA_RADIUS_USER_ONLINE_RESPONSE_200_RESULT_TYPE_0_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_RADIUS_USER_ONLINE_RESPONSE_200_RESULT_TYPE_0_SOURCE_VALUES!r}")
