from typing import Literal

TeamsDirectRoutingSuspendedByType1 = Literal['account', 'checkNetworks']

TEAMS_DIRECT_ROUTING_SUSPENDED_BY_TYPE_1_VALUES: set[TeamsDirectRoutingSuspendedByType1] = { 'account', 'checkNetworks',  }

def check_teams_direct_routing_suspended_by_type_1(value: str) -> TeamsDirectRoutingSuspendedByType1:
    if value in TEAMS_DIRECT_ROUTING_SUSPENDED_BY_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TEAMS_DIRECT_ROUTING_SUSPENDED_BY_TYPE_1_VALUES!r}")
