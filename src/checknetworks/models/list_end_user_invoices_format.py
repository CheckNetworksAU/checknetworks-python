from typing import Literal

ListEndUserInvoicesFormat = Literal['csv', 'ndjson']

LIST_END_USER_INVOICES_FORMAT_VALUES: set[ListEndUserInvoicesFormat] = { 'csv', 'ndjson',  }

def check_list_end_user_invoices_format(value: str) -> ListEndUserInvoicesFormat:
    if value in LIST_END_USER_INVOICES_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_END_USER_INVOICES_FORMAT_VALUES!r}")
