from typing import Literal

SipTrunkPendingPlanChangeType0Direction = Literal['downgrade', 'none', 'upgrade']

SIP_TRUNK_PENDING_PLAN_CHANGE_TYPE_0_DIRECTION_VALUES: set[SipTrunkPendingPlanChangeType0Direction] = { 'downgrade', 'none', 'upgrade',  }

def check_sip_trunk_pending_plan_change_type_0_direction(value: str) -> SipTrunkPendingPlanChangeType0Direction:
    if value in SIP_TRUNK_PENDING_PLAN_CHANGE_TYPE_0_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIP_TRUNK_PENDING_PLAN_CHANGE_TYPE_0_DIRECTION_VALUES!r}")
