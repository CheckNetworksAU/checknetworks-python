from typing import Literal

DataOrderCreateIpv4TypeType2Type1 = Literal['cgnat', 'dynamic', 'static']

DATA_ORDER_CREATE_IPV_4_TYPE_TYPE_2_TYPE_1_VALUES: set[DataOrderCreateIpv4TypeType2Type1] = { 'cgnat', 'dynamic', 'static',  }

def check_data_order_create_ipv_4_type_type_2_type_1(value: str) -> DataOrderCreateIpv4TypeType2Type1:
    if value in DATA_ORDER_CREATE_IPV_4_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_CREATE_IPV_4_TYPE_TYPE_2_TYPE_1_VALUES!r}")
