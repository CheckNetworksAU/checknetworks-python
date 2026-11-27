from typing import Literal

DataOrderNetwork = Literal['nbn', 'opticomm']

DATA_ORDER_NETWORK_VALUES: set[DataOrderNetwork] = { 'nbn', 'opticomm',  }

def check_data_order_network(value: str) -> DataOrderNetwork:
    if value in DATA_ORDER_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_NETWORK_VALUES!r}")
