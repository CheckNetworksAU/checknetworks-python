from typing import Literal

NetworkOutageType = Literal['planned', 'unplanned']

NETWORK_OUTAGE_TYPE_VALUES: set[NetworkOutageType] = { 'planned', 'unplanned',  }

def check_network_outage_type(value: str) -> NetworkOutageType:
    if value in NETWORK_OUTAGE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NETWORK_OUTAGE_TYPE_VALUES!r}")
