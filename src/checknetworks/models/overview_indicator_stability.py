from typing import Literal

OverviewIndicatorStability = Literal['Amber', 'Green', 'Grey', 'Red']

OVERVIEW_INDICATOR_STABILITY_VALUES: set[OverviewIndicatorStability] = { 'Amber', 'Green', 'Grey', 'Red',  }

def check_overview_indicator_stability(value: str) -> OverviewIndicatorStability:
    if value in OVERVIEW_INDICATOR_STABILITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OVERVIEW_INDICATOR_STABILITY_VALUES!r}")
