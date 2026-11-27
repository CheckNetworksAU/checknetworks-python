from typing import Literal

DataDelayedOrderCreateTransferType = Literal['Service Transfer', 'Service Transfer Reversal']

DATA_DELAYED_ORDER_CREATE_TRANSFER_TYPE_VALUES: set[DataDelayedOrderCreateTransferType] = { 'Service Transfer', 'Service Transfer Reversal',  }

def check_data_delayed_order_create_transfer_type(value: str) -> DataDelayedOrderCreateTransferType:
    if value in DATA_DELAYED_ORDER_CREATE_TRANSFER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_DELAYED_ORDER_CREATE_TRANSFER_TYPE_VALUES!r}")
