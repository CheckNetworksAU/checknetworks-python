from typing import Literal

Schema3OverlapPeriod = Literal['0', '4']

SCHEMA_3_OVERLAP_PERIOD_VALUES: set[Schema3OverlapPeriod] = { '0', '4',  }

def check_schema_3_overlap_period(value: str) -> Schema3OverlapPeriod:
    if value in SCHEMA_3_OVERLAP_PERIOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SCHEMA_3_OVERLAP_PERIOD_VALUES!r}")
