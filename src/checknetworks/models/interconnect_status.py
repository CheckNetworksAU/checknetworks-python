from typing import Literal

InterconnectStatus = Literal['active', 'commissioning', 'disabled']

INTERCONNECT_STATUS_VALUES: set[InterconnectStatus] = { 'active', 'commissioning', 'disabled',  }

def check_interconnect_status(value: str) -> InterconnectStatus:
    if value in INTERCONNECT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INTERCONNECT_STATUS_VALUES!r}")
