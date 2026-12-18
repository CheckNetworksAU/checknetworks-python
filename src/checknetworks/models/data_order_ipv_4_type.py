from typing import Literal

DataOrderIpv4Type = Literal['cgnat', 'dynamic', 'static']

DATA_ORDER_IPV_4_TYPE_VALUES: set[DataOrderIpv4Type] = { 'cgnat', 'dynamic', 'static',  }

def check_data_order_ipv_4_type(value: str) -> DataOrderIpv4Type:
    if value in DATA_ORDER_IPV_4_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_IPV_4_TYPE_VALUES!r}")
