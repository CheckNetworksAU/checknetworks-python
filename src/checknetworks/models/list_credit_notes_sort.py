from typing import Literal

ListCreditNotesSort = Literal['-issuedAt', '-total', 'issuedAt', 'total']

LIST_CREDIT_NOTES_SORT_VALUES: set[ListCreditNotesSort] = { '-issuedAt', '-total', 'issuedAt', 'total',  }

def check_list_credit_notes_sort(value: str) -> ListCreditNotesSort:
    if value in LIST_CREDIT_NOTES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_CREDIT_NOTES_SORT_VALUES!r}")
