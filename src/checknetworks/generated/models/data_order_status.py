from typing import Literal

DataOrderStatus = Literal['Completed', 'Failed', 'InProgress']

DATA_ORDER_STATUS_VALUES: set[DataOrderStatus] = { 'Completed', 'Failed', 'InProgress',  }

def check_data_order_status(value: str) -> DataOrderStatus:
    if value in DATA_ORDER_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_STATUS_VALUES!r}")
