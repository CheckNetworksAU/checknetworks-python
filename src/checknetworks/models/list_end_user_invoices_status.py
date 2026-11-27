from typing import Literal

ListEndUserInvoicesStatus = Literal['overdue', 'paid', 'unpaid', 'void']

LIST_END_USER_INVOICES_STATUS_VALUES: set[ListEndUserInvoicesStatus] = { 'overdue', 'paid', 'unpaid', 'void',  }

def check_list_end_user_invoices_status(value: str) -> ListEndUserInvoicesStatus:
    if value in LIST_END_USER_INVOICES_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_END_USER_INVOICES_STATUS_VALUES!r}")
