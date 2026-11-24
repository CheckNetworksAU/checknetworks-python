from typing import Literal

OverviewIndicatorPerformance = Literal['Amber', 'Green', 'Grey', 'Red']

OVERVIEW_INDICATOR_PERFORMANCE_VALUES: set[OverviewIndicatorPerformance] = { 'Amber', 'Green', 'Grey', 'Red',  }

def check_overview_indicator_performance(value: str) -> OverviewIndicatorPerformance:
    if value in OVERVIEW_INDICATOR_PERFORMANCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OVERVIEW_INDICATOR_PERFORMANCE_VALUES!r}")
