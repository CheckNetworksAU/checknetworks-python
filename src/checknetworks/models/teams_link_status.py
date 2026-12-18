from typing import Literal

TeamsLinkStatus = Literal['active', 'inactive', 'unlinked']

TEAMS_LINK_STATUS_VALUES: set[TeamsLinkStatus] = { 'active', 'inactive', 'unlinked',  }

def check_teams_link_status(value: str) -> TeamsLinkStatus:
    if value in TEAMS_LINK_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TEAMS_LINK_STATUS_VALUES!r}")
