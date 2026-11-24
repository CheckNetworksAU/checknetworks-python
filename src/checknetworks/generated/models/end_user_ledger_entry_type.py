from typing import Literal

EndUserLedgerEntryType = Literal['adjustment', 'credit_note', 'invoice', 'invoice_void', 'opening_balance', 'payment', 'payment_reversal']

END_USER_LEDGER_ENTRY_TYPE_VALUES: set[EndUserLedgerEntryType] = { 'adjustment', 'credit_note', 'invoice', 'invoice_void', 'opening_balance', 'payment', 'payment_reversal',  }

def check_end_user_ledger_entry_type(value: str) -> EndUserLedgerEntryType:
    if value in END_USER_LEDGER_ENTRY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_LEDGER_ENTRY_TYPE_VALUES!r}")
