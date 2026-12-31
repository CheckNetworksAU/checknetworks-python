from typing import Literal

ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType3Type1 = Literal['added', 'first']

LIST_END_USER_INVOICE_APPROVALS_RESPONSE_200_RESULTS_ITEM_ADVANCE_BILL_TYPE_3_TYPE_1_VALUES: set[ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType3Type1] = { 'added', 'first',  }

def check_list_end_user_invoice_approvals_response_200_results_item_advance_bill_type_3_type_1(value: str) -> ListEndUserInvoiceApprovalsResponse200ResultsItemAdvanceBillType3Type1:
    if value in LIST_END_USER_INVOICE_APPROVALS_RESPONSE_200_RESULTS_ITEM_ADVANCE_BILL_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_END_USER_INVOICE_APPROVALS_RESPONSE_200_RESULTS_ITEM_ADVANCE_BILL_TYPE_3_TYPE_1_VALUES!r}")
