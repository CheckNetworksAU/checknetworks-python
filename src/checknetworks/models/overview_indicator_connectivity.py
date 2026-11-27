from typing import Literal

OverviewIndicatorConnectivity = Literal['Amber', 'Green', 'Grey', 'Red']

OVERVIEW_INDICATOR_CONNECTIVITY_VALUES: set[OverviewIndicatorConnectivity] = { 'Amber', 'Green', 'Grey', 'Red',  }

def check_overview_indicator_connectivity(value: str) -> OverviewIndicatorConnectivity:
    if value in OVERVIEW_INDICATOR_CONNECTIVITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OVERVIEW_INDICATOR_CONNECTIVITY_VALUES!r}")
