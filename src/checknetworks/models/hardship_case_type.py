from typing import Literal

HardshipCaseType = Literal['hardship_case']

HARDSHIP_CASE_TYPE_VALUES: set[HardshipCaseType] = { 'hardship_case',  }

def check_hardship_case_type(value: str) -> HardshipCaseType:
    if value in HARDSHIP_CASE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_CASE_TYPE_VALUES!r}")
