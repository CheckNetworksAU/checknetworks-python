from typing import Literal

ListEndUserInvoiceApprovalsResponse200ResultsItemMissingDetailsItem = Literal['assistancePolicy', 'billingPhone', 'brandApproval', 'feeFreeMethod', 'registration']

LIST_END_USER_INVOICE_APPROVALS_RESPONSE_200_RESULTS_ITEM_MISSING_DETAILS_ITEM_VALUES: set[ListEndUserInvoiceApprovalsResponse200ResultsItemMissingDetailsItem] = { 'assistancePolicy', 'billingPhone', 'brandApproval', 'feeFreeMethod', 'registration',  }

def check_list_end_user_invoice_approvals_response_200_results_item_missing_details_item(value: str) -> ListEndUserInvoiceApprovalsResponse200ResultsItemMissingDetailsItem:
    if value in LIST_END_USER_INVOICE_APPROVALS_RESPONSE_200_RESULTS_ITEM_MISSING_DETAILS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_END_USER_INVOICE_APPROVALS_RESPONSE_200_RESULTS_ITEM_MISSING_DETAILS_ITEM_VALUES!r}")
