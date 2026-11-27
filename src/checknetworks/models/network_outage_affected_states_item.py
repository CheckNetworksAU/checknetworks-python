from typing import Literal

NetworkOutageAffectedStatesItem = Literal['ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

NETWORK_OUTAGE_AFFECTED_STATES_ITEM_VALUES: set[NetworkOutageAffectedStatesItem] = { 'ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_network_outage_affected_states_item(value: str) -> NetworkOutageAffectedStatesItem:
    if value in NETWORK_OUTAGE_AFFECTED_STATES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NETWORK_OUTAGE_AFFECTED_STATES_ITEM_VALUES!r}")
