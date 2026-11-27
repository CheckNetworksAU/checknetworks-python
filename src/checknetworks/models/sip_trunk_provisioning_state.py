from typing import Literal

SipTrunkProvisioningState = Literal['active', 'pending']

SIP_TRUNK_PROVISIONING_STATE_VALUES: set[SipTrunkProvisioningState] = { 'active', 'pending',  }

def check_sip_trunk_provisioning_state(value: str) -> SipTrunkProvisioningState:
    if value in SIP_TRUNK_PROVISIONING_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIP_TRUNK_PROVISIONING_STATE_VALUES!r}")
