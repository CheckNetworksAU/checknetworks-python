from typing import Literal

ResidentialLineSuspendedByType2Type1 = Literal['account', 'checkNetworks']

RESIDENTIAL_LINE_SUSPENDED_BY_TYPE_2_TYPE_1_VALUES: set[ResidentialLineSuspendedByType2Type1] = { 'account', 'checkNetworks',  }

def check_residential_line_suspended_by_type_2_type_1(value: str) -> ResidentialLineSuspendedByType2Type1:
    if value in RESIDENTIAL_LINE_SUSPENDED_BY_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RESIDENTIAL_LINE_SUSPENDED_BY_TYPE_2_TYPE_1_VALUES!r}")
