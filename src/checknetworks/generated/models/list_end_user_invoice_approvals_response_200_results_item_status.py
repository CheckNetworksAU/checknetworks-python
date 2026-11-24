from typing import Literal

ListEndUserInvoiceApprovalsResponse200ResultsItemStatus = Literal['held']

LIST_END_USER_INVOICE_APPROVALS_RESPONSE_200_RESULTS_ITEM_STATUS_VALUES: set[ListEndUserInvoiceApprovalsResponse200ResultsItemStatus] = { 'held',  }

def check_list_end_user_invoice_approvals_response_200_results_item_status(value: str) -> ListEndUserInvoiceApprovalsResponse200ResultsItemStatus:
    if value in LIST_END_USER_INVOICE_APPROVALS_RESPONSE_200_RESULTS_ITEM_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_END_USER_INVOICE_APPROVALS_RESPONSE_200_RESULTS_ITEM_STATUS_VALUES!r}")
