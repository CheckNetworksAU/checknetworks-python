from typing import Literal

UpdateTeamsDirectRoutingBodyForwardCallerId = Literal['diverting_number', 'original_caller']

UPDATE_TEAMS_DIRECT_ROUTING_BODY_FORWARD_CALLER_ID_VALUES: set[UpdateTeamsDirectRoutingBodyForwardCallerId] = { 'diverting_number', 'original_caller',  }

def check_update_teams_direct_routing_body_forward_caller_id(value: str) -> UpdateTeamsDirectRoutingBodyForwardCallerId:
    if value in UPDATE_TEAMS_DIRECT_ROUTING_BODY_FORWARD_CALLER_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_TEAMS_DIRECT_ROUTING_BODY_FORWARD_CALLER_ID_VALUES!r}")
