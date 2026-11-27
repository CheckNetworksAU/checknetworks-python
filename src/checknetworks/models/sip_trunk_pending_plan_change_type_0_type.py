from typing import Literal

SipTrunkPendingPlanChangeType0Type = Literal['payg', 'ultimate']

SIP_TRUNK_PENDING_PLAN_CHANGE_TYPE_0_TYPE_VALUES: set[SipTrunkPendingPlanChangeType0Type] = { 'payg', 'ultimate',  }

def check_sip_trunk_pending_plan_change_type_0_type(value: str) -> SipTrunkPendingPlanChangeType0Type:
    if value in SIP_TRUNK_PENDING_PLAN_CHANGE_TYPE_0_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIP_TRUNK_PENDING_PLAN_CHANGE_TYPE_0_TYPE_VALUES!r}")
