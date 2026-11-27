from typing import Literal

SummariseCdrsPeriod = Literal['unbilled']

SUMMARISE_CDRS_PERIOD_VALUES: set[SummariseCdrsPeriod] = { 'unbilled',  }

def check_summarise_cdrs_period(value: str) -> SummariseCdrsPeriod:
    if value in SUMMARISE_CDRS_PERIOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUMMARISE_CDRS_PERIOD_VALUES!r}")
