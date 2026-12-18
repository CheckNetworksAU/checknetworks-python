from typing import Literal

TeamsDirectRoutingDefaultStateType3Type1 = Literal['ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

TEAMS_DIRECT_ROUTING_DEFAULT_STATE_TYPE_3_TYPE_1_VALUES: set[TeamsDirectRoutingDefaultStateType3Type1] = { 'ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_teams_direct_routing_default_state_type_3_type_1(value: str) -> TeamsDirectRoutingDefaultStateType3Type1:
    if value in TEAMS_DIRECT_ROUTING_DEFAULT_STATE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TEAMS_DIRECT_ROUTING_DEFAULT_STATE_TYPE_3_TYPE_1_VALUES!r}")
