from typing import Literal

QuoteZone = Literal['CBD', 'Zone 1', 'Zone 2', 'Zone 3']

QUOTE_ZONE_VALUES: set[QuoteZone] = { 'CBD', 'Zone 1', 'Zone 2', 'Zone 3',  }

def check_quote_zone(value: str) -> QuoteZone:
    if value in QUOTE_ZONE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUOTE_ZONE_VALUES!r}")
