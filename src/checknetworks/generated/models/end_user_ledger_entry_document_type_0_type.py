from typing import Literal

EndUserLedgerEntryDocumentType0Type = Literal['retail_credit_note', 'retail_invoice']

END_USER_LEDGER_ENTRY_DOCUMENT_TYPE_0_TYPE_VALUES: set[EndUserLedgerEntryDocumentType0Type] = { 'retail_credit_note', 'retail_invoice',  }

def check_end_user_ledger_entry_document_type_0_type(value: str) -> EndUserLedgerEntryDocumentType0Type:
    if value in END_USER_LEDGER_ENTRY_DOCUMENT_TYPE_0_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_LEDGER_ENTRY_DOCUMENT_TYPE_0_TYPE_VALUES!r}")
