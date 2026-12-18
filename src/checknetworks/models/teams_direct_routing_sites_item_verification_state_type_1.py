from typing import Literal

TeamsDirectRoutingSitesItemVerificationStateType1 = Literal['failed', 'pending', 'published', 'removing']

TEAMS_DIRECT_ROUTING_SITES_ITEM_VERIFICATION_STATE_TYPE_1_VALUES: set[TeamsDirectRoutingSitesItemVerificationStateType1] = { 'failed', 'pending', 'published', 'removing',  }

def check_teams_direct_routing_sites_item_verification_state_type_1(value: str) -> TeamsDirectRoutingSitesItemVerificationStateType1:
    if value in TEAMS_DIRECT_ROUTING_SITES_ITEM_VERIFICATION_STATE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TEAMS_DIRECT_ROUTING_SITES_ITEM_VERIFICATION_STATE_TYPE_1_VALUES!r}")
