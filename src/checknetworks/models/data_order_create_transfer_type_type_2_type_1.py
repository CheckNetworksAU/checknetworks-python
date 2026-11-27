from typing import Literal

DataOrderCreateTransferTypeType2Type1 = Literal['Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal']

DATA_ORDER_CREATE_TRANSFER_TYPE_TYPE_2_TYPE_1_VALUES: set[DataOrderCreateTransferTypeType2Type1] = { 'Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal',  }

def check_data_order_create_transfer_type_type_2_type_1(value: str) -> DataOrderCreateTransferTypeType2Type1:
    if value in DATA_ORDER_CREATE_TRANSFER_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_CREATE_TRANSFER_TYPE_TYPE_2_TYPE_1_VALUES!r}")
