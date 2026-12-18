from typing import Literal

TeamsDirectRoutingSitesItemVerificationStateType2Type1 = Literal['failed', 'pending', 'published', 'removing']

TEAMS_DIRECT_ROUTING_SITES_ITEM_VERIFICATION_STATE_TYPE_2_TYPE_1_VALUES: set[TeamsDirectRoutingSitesItemVerificationStateType2Type1] = { 'failed', 'pending', 'published', 'removing',  }

def check_teams_direct_routing_sites_item_verification_state_type_2_type_1(value: str) -> TeamsDirectRoutingSitesItemVerificationStateType2Type1:
    if value in TEAMS_DIRECT_ROUTING_SITES_ITEM_VERIFICATION_STATE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TEAMS_DIRECT_ROUTING_SITES_ITEM_VERIFICATION_STATE_TYPE_2_TYPE_1_VALUES!r}")
