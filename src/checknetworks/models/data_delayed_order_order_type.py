from typing import Literal

DataDelayedOrderOrderType = Literal['Connect', 'Disconnect', 'Modify']

DATA_DELAYED_ORDER_ORDER_TYPE_VALUES: set[DataDelayedOrderOrderType] = { 'Connect', 'Disconnect', 'Modify',  }

def check_data_delayed_order_order_type(value: str) -> DataDelayedOrderOrderType:
    if value in DATA_DELAYED_ORDER_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_DELAYED_ORDER_ORDER_TYPE_VALUES!r}")
