from typing import Literal

TeamsDirectRoutingForwardCallerId = Literal['diverting_number', 'original_caller']

TEAMS_DIRECT_ROUTING_FORWARD_CALLER_ID_VALUES: set[TeamsDirectRoutingForwardCallerId] = { 'diverting_number', 'original_caller',  }

def check_teams_direct_routing_forward_caller_id(value: str) -> TeamsDirectRoutingForwardCallerId:
    if value in TEAMS_DIRECT_ROUTING_FORWARD_CALLER_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TEAMS_DIRECT_ROUTING_FORWARD_CALLER_ID_VALUES!r}")
