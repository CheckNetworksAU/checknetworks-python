from typing import Literal

DataProvisioningRecordIpv4TypeType2Type1 = Literal['cgnat', 'dynamic', 'static']

DATA_PROVISIONING_RECORD_IPV_4_TYPE_TYPE_2_TYPE_1_VALUES: set[DataProvisioningRecordIpv4TypeType2Type1] = { 'cgnat', 'dynamic', 'static',  }

def check_data_provisioning_record_ipv_4_type_type_2_type_1(value: str) -> DataProvisioningRecordIpv4TypeType2Type1:
    if value in DATA_PROVISIONING_RECORD_IPV_4_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_PROVISIONING_RECORD_IPV_4_TYPE_TYPE_2_TYPE_1_VALUES!r}")
