from typing import Literal

RetailCreditNoteStatus = Literal['issued']

RETAIL_CREDIT_NOTE_STATUS_VALUES: set[RetailCreditNoteStatus] = { 'issued',  }

def check_retail_credit_note_status(value: str) -> RetailCreditNoteStatus:
    if value in RETAIL_CREDIT_NOTE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_CREDIT_NOTE_STATUS_VALUES!r}")
