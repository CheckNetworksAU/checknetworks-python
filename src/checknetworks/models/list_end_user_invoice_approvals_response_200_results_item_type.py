from typing import Literal

ListEndUserInvoiceApprovalsResponse200ResultsItemType = Literal['retail_invoice']

LIST_END_USER_INVOICE_APPROVALS_RESPONSE_200_RESULTS_ITEM_TYPE_VALUES: set[ListEndUserInvoiceApprovalsResponse200ResultsItemType] = { 'retail_invoice',  }

def check_list_end_user_invoice_approvals_response_200_results_item_type(value: str) -> ListEndUserInvoiceApprovalsResponse200ResultsItemType:
    if value in LIST_END_USER_INVOICE_APPROVALS_RESPONSE_200_RESULTS_ITEM_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_END_USER_INVOICE_APPROVALS_RESPONSE_200_RESULTS_ITEM_TYPE_VALUES!r}")
