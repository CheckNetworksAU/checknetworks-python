from typing import Literal

SipTrunkStatus = Literal['active', 'cancelled', 'suspended']

SIP_TRUNK_STATUS_VALUES: set[SipTrunkStatus] = { 'active', 'cancelled', 'suspended',  }

def check_sip_trunk_status(value: str) -> SipTrunkStatus:
    if value in SIP_TRUNK_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIP_TRUNK_STATUS_VALUES!r}")
