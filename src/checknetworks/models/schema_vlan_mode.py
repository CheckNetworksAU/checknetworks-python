from typing import Literal

SchemaVlanMode = Literal['Default-Mapped', 'Tagged']

SCHEMA_VLAN_MODE_VALUES: set[SchemaVlanMode] = { 'Default-Mapped', 'Tagged',  }

def check_schema_vlan_mode(value: str) -> SchemaVlanMode:
    if value in SCHEMA_VLAN_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SCHEMA_VLAN_MODE_VALUES!r}")
