from typing import Literal

ServiceTypeVlanMode = Literal['Default-Mapped', 'PCP', 'Tagged']

SERVICE_TYPE_VLAN_MODE_VALUES: set[ServiceTypeVlanMode] = { 'Default-Mapped', 'PCP', 'Tagged',  }

def check_service_type_vlan_mode(value: str) -> ServiceTypeVlanMode:
    if value in SERVICE_TYPE_VLAN_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_TYPE_VLAN_MODE_VALUES!r}")
