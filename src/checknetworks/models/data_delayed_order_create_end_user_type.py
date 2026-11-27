from typing import Literal

DataDelayedOrderCreateEndUserType = Literal['Business', 'Residential']

DATA_DELAYED_ORDER_CREATE_END_USER_TYPE_VALUES: set[DataDelayedOrderCreateEndUserType] = { 'Business', 'Residential',  }

def check_data_delayed_order_create_end_user_type(value: str) -> DataDelayedOrderCreateEndUserType:
    if value in DATA_DELAYED_ORDER_CREATE_END_USER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_DELAYED_ORDER_CREATE_END_USER_TYPE_VALUES!r}")
