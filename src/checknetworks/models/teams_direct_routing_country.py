from typing import Literal

TeamsDirectRoutingCountry = Literal['AU']

TEAMS_DIRECT_ROUTING_COUNTRY_VALUES: set[TeamsDirectRoutingCountry] = { 'AU',  }

def check_teams_direct_routing_country(value: str) -> TeamsDirectRoutingCountry:
    if value in TEAMS_DIRECT_ROUTING_COUNTRY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TEAMS_DIRECT_ROUTING_COUNTRY_VALUES!r}")
