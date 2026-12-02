from typing import Literal

ResidentialLineSuspendedByType1 = Literal['account', 'checkNetworks']

RESIDENTIAL_LINE_SUSPENDED_BY_TYPE_1_VALUES: set[ResidentialLineSuspendedByType1] = { 'account', 'checkNetworks',  }

def check_residential_line_suspended_by_type_1(value: str) -> ResidentialLineSuspendedByType1:
    if value in RESIDENTIAL_LINE_SUSPENDED_BY_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RESIDENTIAL_LINE_SUSPENDED_BY_TYPE_1_VALUES!r}")
