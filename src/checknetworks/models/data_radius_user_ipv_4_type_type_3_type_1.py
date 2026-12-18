from typing import Literal

DataRadiusUserIpv4TypeType3Type1 = Literal['cgnat', 'dynamic', 'static']

DATA_RADIUS_USER_IPV_4_TYPE_TYPE_3_TYPE_1_VALUES: set[DataRadiusUserIpv4TypeType3Type1] = { 'cgnat', 'dynamic', 'static',  }

def check_data_radius_user_ipv_4_type_type_3_type_1(value: str) -> DataRadiusUserIpv4TypeType3Type1:
    if value in DATA_RADIUS_USER_IPV_4_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_RADIUS_USER_IPV_4_TYPE_TYPE_3_TYPE_1_VALUES!r}")
