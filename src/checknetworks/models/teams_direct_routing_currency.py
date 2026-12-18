from typing import Literal

TeamsDirectRoutingCurrency = Literal['AUD']

TEAMS_DIRECT_ROUTING_CURRENCY_VALUES: set[TeamsDirectRoutingCurrency] = { 'AUD',  }

def check_teams_direct_routing_currency(value: str) -> TeamsDirectRoutingCurrency:
    if value in TEAMS_DIRECT_ROUTING_CURRENCY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TEAMS_DIRECT_ROUTING_CURRENCY_VALUES!r}")
