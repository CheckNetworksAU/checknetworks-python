from typing import Literal

ColocationOrderServiceType0State = Literal['active', 'decommissioned', 'pending', 'suspended']

COLOCATION_ORDER_SERVICE_TYPE_0_STATE_VALUES: set[ColocationOrderServiceType0State] = { 'active', 'decommissioned', 'pending', 'suspended',  }

def check_colocation_order_service_type_0_state(value: str) -> ColocationOrderServiceType0State:
    if value in COLOCATION_ORDER_SERVICE_TYPE_0_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {COLOCATION_ORDER_SERVICE_TYPE_0_STATE_VALUES!r}")
