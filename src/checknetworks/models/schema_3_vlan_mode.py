from typing import Literal

Schema3VlanMode = Literal['Default-Mapped', 'Tagged']

SCHEMA_3_VLAN_MODE_VALUES: set[Schema3VlanMode] = { 'Default-Mapped', 'Tagged',  }

def check_schema_3_vlan_mode(value: str) -> Schema3VlanMode:
    if value in SCHEMA_3_VLAN_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SCHEMA_3_VLAN_MODE_VALUES!r}")
