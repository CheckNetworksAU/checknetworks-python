from typing import Literal

DataProvisioningResultResultIpv4TypeType2Type1 = Literal['cgnat', 'dynamic', 'static']

DATA_PROVISIONING_RESULT_RESULT_IPV_4_TYPE_TYPE_2_TYPE_1_VALUES: set[DataProvisioningResultResultIpv4TypeType2Type1] = { 'cgnat', 'dynamic', 'static',  }

def check_data_provisioning_result_result_ipv_4_type_type_2_type_1(value: str) -> DataProvisioningResultResultIpv4TypeType2Type1:
    if value in DATA_PROVISIONING_RESULT_RESULT_IPV_4_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_PROVISIONING_RESULT_RESULT_IPV_4_TYPE_TYPE_2_TYPE_1_VALUES!r}")
