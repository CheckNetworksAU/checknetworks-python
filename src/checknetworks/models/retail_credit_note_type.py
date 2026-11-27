from typing import Literal

RetailCreditNoteType = Literal['retail_credit_note']

RETAIL_CREDIT_NOTE_TYPE_VALUES: set[RetailCreditNoteType] = { 'retail_credit_note',  }

def check_retail_credit_note_type(value: str) -> RetailCreditNoteType:
    if value in RETAIL_CREDIT_NOTE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_CREDIT_NOTE_TYPE_VALUES!r}")
