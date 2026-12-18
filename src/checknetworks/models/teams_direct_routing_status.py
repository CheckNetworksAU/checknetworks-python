from typing import Literal

TeamsDirectRoutingStatus = Literal['active', 'cancelled', 'suspended']

TEAMS_DIRECT_ROUTING_STATUS_VALUES: set[TeamsDirectRoutingStatus] = { 'active', 'cancelled', 'suspended',  }

def check_teams_direct_routing_status(value: str) -> TeamsDirectRoutingStatus:
    if value in TEAMS_DIRECT_ROUTING_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TEAMS_DIRECT_ROUTING_STATUS_VALUES!r}")
