from typing import Literal

SetTeamsDirectRoutingVerificationSite = Literal['nsw', 'qld']

SET_TEAMS_DIRECT_ROUTING_VERIFICATION_SITE_VALUES: set[SetTeamsDirectRoutingVerificationSite] = { 'nsw', 'qld',  }

def check_set_teams_direct_routing_verification_site(value: str) -> SetTeamsDirectRoutingVerificationSite:
    if value in SET_TEAMS_DIRECT_ROUTING_VERIFICATION_SITE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SET_TEAMS_DIRECT_ROUTING_VERIFICATION_SITE_VALUES!r}")
