from typing import Literal

ProvisioningDetailsProtocol = Literal['IPoE', 'PPPoE']

PROVISIONING_DETAILS_PROTOCOL_VALUES: set[ProvisioningDetailsProtocol] = { 'IPoE', 'PPPoE',  }

def check_provisioning_details_protocol(value: str) -> ProvisioningDetailsProtocol:
    if value in PROVISIONING_DETAILS_PROTOCOL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROVISIONING_DETAILS_PROTOCOL_VALUES!r}")
