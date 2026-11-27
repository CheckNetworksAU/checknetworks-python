from typing import Literal

QuoteRegion = Literal['Region 1', 'Region 2', 'Region 3', 'Region 4']

QUOTE_REGION_VALUES: set[QuoteRegion] = { 'Region 1', 'Region 2', 'Region 3', 'Region 4',  }

def check_quote_region(value: str) -> QuoteRegion:
    if value in QUOTE_REGION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUOTE_REGION_VALUES!r}")
