from typing import Literal

TeamsDirectRoutingSuspendedByType2Type1 = Literal['account', 'checkNetworks']

TEAMS_DIRECT_ROUTING_SUSPENDED_BY_TYPE_2_TYPE_1_VALUES: set[TeamsDirectRoutingSuspendedByType2Type1] = { 'account', 'checkNetworks',  }

def check_teams_direct_routing_suspended_by_type_2_type_1(value: str) -> TeamsDirectRoutingSuspendedByType2Type1:
    if value in TEAMS_DIRECT_ROUTING_SUSPENDED_BY_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TEAMS_DIRECT_ROUTING_SUSPENDED_BY_TYPE_2_TYPE_1_VALUES!r}")
