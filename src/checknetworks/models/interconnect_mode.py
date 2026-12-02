from typing import Literal

InterconnectMode = Literal['per_poi', 'single']

INTERCONNECT_MODE_VALUES: set[InterconnectMode] = { 'per_poi', 'single',  }

def check_interconnect_mode(value: str) -> InterconnectMode:
    if value in INTERCONNECT_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INTERCONNECT_MODE_VALUES!r}")
