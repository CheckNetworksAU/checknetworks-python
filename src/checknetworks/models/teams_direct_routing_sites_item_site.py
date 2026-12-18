from typing import Literal

TeamsDirectRoutingSitesItemSite = Literal['nsw', 'qld']

TEAMS_DIRECT_ROUTING_SITES_ITEM_SITE_VALUES: set[TeamsDirectRoutingSitesItemSite] = { 'nsw', 'qld',  }

def check_teams_direct_routing_sites_item_site(value: str) -> TeamsDirectRoutingSitesItemSite:
    if value in TEAMS_DIRECT_ROUTING_SITES_ITEM_SITE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TEAMS_DIRECT_ROUTING_SITES_ITEM_SITE_VALUES!r}")
