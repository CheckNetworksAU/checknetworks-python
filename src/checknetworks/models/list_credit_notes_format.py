from typing import Literal

ListCreditNotesFormat = Literal['csv', 'ndjson']

LIST_CREDIT_NOTES_FORMAT_VALUES: set[ListCreditNotesFormat] = { 'csv', 'ndjson',  }

def check_list_credit_notes_format(value: str) -> ListCreditNotesFormat:
    if value in LIST_CREDIT_NOTES_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_CREDIT_NOTES_FORMAT_VALUES!r}")
