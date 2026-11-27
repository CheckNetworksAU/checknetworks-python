from typing import Literal

SipTrunkSuspendedByType1 = Literal['account', 'checkNetworks']

SIP_TRUNK_SUSPENDED_BY_TYPE_1_VALUES: set[SipTrunkSuspendedByType1] = { 'account', 'checkNetworks',  }

def check_sip_trunk_suspended_by_type_1(value: str) -> SipTrunkSuspendedByType1:
    if value in SIP_TRUNK_SUSPENDED_BY_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIP_TRUNK_SUSPENDED_BY_TYPE_1_VALUES!r}")
