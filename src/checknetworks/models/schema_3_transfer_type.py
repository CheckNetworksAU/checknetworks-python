from typing import Literal

Schema3TransferType = Literal['Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal']

SCHEMA_3_TRANSFER_TYPE_VALUES: set[Schema3TransferType] = { 'Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal',  }

def check_schema_3_transfer_type(value: str) -> Schema3TransferType:
    if value in SCHEMA_3_TRANSFER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SCHEMA_3_TRANSFER_TYPE_VALUES!r}")
