from typing import Literal

ListInvoicesSort = Literal['-dueDate', '-issuedAt', '-total', 'dueDate', 'issuedAt', 'total']

LIST_INVOICES_SORT_VALUES: set[ListInvoicesSort] = { '-dueDate', '-issuedAt', '-total', 'dueDate', 'issuedAt', 'total',  }

def check_list_invoices_sort(value: str) -> ListInvoicesSort:
    if value in LIST_INVOICES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_INVOICES_SORT_VALUES!r}")
