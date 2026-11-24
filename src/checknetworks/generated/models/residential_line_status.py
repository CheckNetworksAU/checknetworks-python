from typing import Literal

ResidentialLineStatus = Literal['active', 'cancelled', 'suspended']

RESIDENTIAL_LINE_STATUS_VALUES: set[ResidentialLineStatus] = { 'active', 'cancelled', 'suspended',  }

def check_residential_line_status(value: str) -> ResidentialLineStatus:
    if value in RESIDENTIAL_LINE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RESIDENTIAL_LINE_STATUS_VALUES!r}")
