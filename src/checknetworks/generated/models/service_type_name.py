from typing import Literal

ServiceTypeName = Literal['Layer 2 - Enterprise Ethernet', 'Layer 2 - TC4', 'Layer 3 - Enterprise Ethernet', 'Layer 3 - IPoE', 'Layer 3 - PPPoE (Mapped)', 'Layer 3 - PPPoE (Tagged)']

SERVICE_TYPE_NAME_VALUES: set[ServiceTypeName] = { 'Layer 2 - Enterprise Ethernet', 'Layer 2 - TC4', 'Layer 3 - Enterprise Ethernet', 'Layer 3 - IPoE', 'Layer 3 - PPPoE (Mapped)', 'Layer 3 - PPPoE (Tagged)',  }

def check_service_type_name(value: str) -> ServiceTypeName:
    if value in SERVICE_TYPE_NAME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_TYPE_NAME_VALUES!r}")
