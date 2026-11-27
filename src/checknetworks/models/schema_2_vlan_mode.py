from typing import Literal

Schema2VlanMode = Literal['Default-Mapped', 'Tagged']

SCHEMA_2_VLAN_MODE_VALUES: set[Schema2VlanMode] = { 'Default-Mapped', 'Tagged',  }

def check_schema_2_vlan_mode(value: str) -> Schema2VlanMode:
    if value in SCHEMA_2_VLAN_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SCHEMA_2_VLAN_MODE_VALUES!r}")
