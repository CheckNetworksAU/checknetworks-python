from typing import Literal

DataOrderCreateTransferTypeType3Type1 = Literal['Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal']

DATA_ORDER_CREATE_TRANSFER_TYPE_TYPE_3_TYPE_1_VALUES: set[DataOrderCreateTransferTypeType3Type1] = { 'Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal',  }

def check_data_order_create_transfer_type_type_3_type_1(value: str) -> DataOrderCreateTransferTypeType3Type1:
    if value in DATA_ORDER_CREATE_TRANSFER_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_CREATE_TRANSFER_TYPE_TYPE_3_TYPE_1_VALUES!r}")
