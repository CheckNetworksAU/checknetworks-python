from typing import Literal

SummariseCdrsDirection = Literal['inbound', 'internal', 'outbound']

SUMMARISE_CDRS_DIRECTION_VALUES: set[SummariseCdrsDirection] = { 'inbound', 'internal', 'outbound',  }

def check_summarise_cdrs_direction(value: str) -> SummariseCdrsDirection:
    if value in SUMMARISE_CDRS_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUMMARISE_CDRS_DIRECTION_VALUES!r}")
