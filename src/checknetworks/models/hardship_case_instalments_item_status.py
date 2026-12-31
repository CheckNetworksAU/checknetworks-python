from typing import Literal

HardshipCaseInstalmentsItemStatus = Literal['due', 'missed', 'paid']

HARDSHIP_CASE_INSTALMENTS_ITEM_STATUS_VALUES: set[HardshipCaseInstalmentsItemStatus] = { 'due', 'missed', 'paid',  }

def check_hardship_case_instalments_item_status(value: str) -> HardshipCaseInstalmentsItemStatus:
    if value in HARDSHIP_CASE_INSTALMENTS_ITEM_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_CASE_INSTALMENTS_ITEM_STATUS_VALUES!r}")
