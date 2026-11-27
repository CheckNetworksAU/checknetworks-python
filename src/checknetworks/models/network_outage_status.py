from typing import Literal

NetworkOutageStatus = Literal['open', 'resolved']

NETWORK_OUTAGE_STATUS_VALUES: set[NetworkOutageStatus] = { 'open', 'resolved',  }

def check_network_outage_status(value: str) -> NetworkOutageStatus:
    if value in NETWORK_OUTAGE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NETWORK_OUTAGE_STATUS_VALUES!r}")
