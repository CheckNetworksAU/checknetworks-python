from typing import Literal

ListInvoicesFormat = Literal['csv', 'ndjson']

LIST_INVOICES_FORMAT_VALUES: set[ListInvoicesFormat] = { 'csv', 'ndjson',  }

def check_list_invoices_format(value: str) -> ListInvoicesFormat:
    if value in LIST_INVOICES_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_INVOICES_FORMAT_VALUES!r}")
