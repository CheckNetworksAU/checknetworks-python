from typing import Literal

DataServiceIpv4ResultResultIpv4TypeType2Type1 = Literal['cgnat', 'dynamic', 'static']

DATA_SERVICE_IPV_4_RESULT_RESULT_IPV_4_TYPE_TYPE_2_TYPE_1_VALUES: set[DataServiceIpv4ResultResultIpv4TypeType2Type1] = { 'cgnat', 'dynamic', 'static',  }

def check_data_service_ipv_4_result_result_ipv_4_type_type_2_type_1(value: str) -> DataServiceIpv4ResultResultIpv4TypeType2Type1:
    if value in DATA_SERVICE_IPV_4_RESULT_RESULT_IPV_4_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_IPV_4_RESULT_RESULT_IPV_4_TYPE_TYPE_2_TYPE_1_VALUES!r}")
