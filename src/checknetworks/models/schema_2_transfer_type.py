from typing import Literal

Schema2TransferType = Literal['Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal']

SCHEMA_2_TRANSFER_TYPE_VALUES: set[Schema2TransferType] = { 'Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal',  }

def check_schema_2_transfer_type(value: str) -> Schema2TransferType:
    if value in SCHEMA_2_TRANSFER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SCHEMA_2_TRANSFER_TYPE_VALUES!r}")
