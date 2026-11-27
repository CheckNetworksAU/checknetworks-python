from typing import Literal

DataDelayedOrderState = Literal['Delayed']

DATA_DELAYED_ORDER_STATE_VALUES: set[DataDelayedOrderState] = { 'Delayed',  }

def check_data_delayed_order_state(value: str) -> DataDelayedOrderState:
    if value in DATA_DELAYED_ORDER_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_DELAYED_ORDER_STATE_VALUES!r}")
