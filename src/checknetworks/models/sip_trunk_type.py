from typing import Literal

SipTrunkType = Literal['payg', 'ultimate']

SIP_TRUNK_TYPE_VALUES: set[SipTrunkType] = { 'payg', 'ultimate',  }

def check_sip_trunk_type(value: str) -> SipTrunkType:
    if value in SIP_TRUNK_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIP_TRUNK_TYPE_VALUES!r}")
