from typing import Literal

TrunkNumberFormat = Literal['international', 'internationalDigits', 'national']

TRUNK_NUMBER_FORMAT_VALUES: set[TrunkNumberFormat] = { 'international', 'internationalDigits', 'national',  }

def check_trunk_number_format(value: str) -> TrunkNumberFormat:
    if value in TRUNK_NUMBER_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRUNK_NUMBER_FORMAT_VALUES!r}")
