from typing import Literal

SchemaTransferType = Literal['Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal']

SCHEMA_TRANSFER_TYPE_VALUES: set[SchemaTransferType] = { 'Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal',  }

def check_schema_transfer_type(value: str) -> SchemaTransferType:
    if value in SCHEMA_TRANSFER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SCHEMA_TRANSFER_TYPE_VALUES!r}")
