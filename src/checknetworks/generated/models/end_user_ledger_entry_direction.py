from typing import Literal

EndUserLedgerEntryDirection = Literal['credit', 'debit']

END_USER_LEDGER_ENTRY_DIRECTION_VALUES: set[EndUserLedgerEntryDirection] = { 'credit', 'debit',  }

def check_end_user_ledger_entry_direction(value: str) -> EndUserLedgerEntryDirection:
    if value in END_USER_LEDGER_ENTRY_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_LEDGER_ENTRY_DIRECTION_VALUES!r}")
