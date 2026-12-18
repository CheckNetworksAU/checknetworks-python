from typing import Literal

TeamsLinkKind = Literal['channel', 'user']

TEAMS_LINK_KIND_VALUES: set[TeamsLinkKind] = { 'channel', 'user',  }

def check_teams_link_kind(value: str) -> TeamsLinkKind:
    if value in TEAMS_LINK_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TEAMS_LINK_KIND_VALUES!r}")
