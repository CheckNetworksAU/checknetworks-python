from typing import Literal

BulkNumbersBodyAction = Literal['emergencyAddress', 'release', 'route']

BULK_NUMBERS_BODY_ACTION_VALUES: set[BulkNumbersBodyAction] = { 'emergencyAddress', 'release', 'route',  }

def check_bulk_numbers_body_action(value: str) -> BulkNumbersBodyAction:
    if value in BULK_NUMBERS_BODY_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BULK_NUMBERS_BODY_ACTION_VALUES!r}")
