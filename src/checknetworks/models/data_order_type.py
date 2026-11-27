from typing import Literal

DataOrderType = Literal['Connect', 'Disconnect', 'Modify']

DATA_ORDER_TYPE_VALUES: set[DataOrderType] = { 'Connect', 'Disconnect', 'Modify',  }

def check_data_order_type(value: str) -> DataOrderType:
    if value in DATA_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_TYPE_VALUES!r}")
