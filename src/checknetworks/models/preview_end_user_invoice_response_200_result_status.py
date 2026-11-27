from typing import Literal

PreviewEndUserInvoiceResponse200ResultStatus = Literal['already_invoiced', 'finally_invoiced', 'nothing_to_bill', 'preview', 'suspended']

PREVIEW_END_USER_INVOICE_RESPONSE_200_RESULT_STATUS_VALUES: set[PreviewEndUserInvoiceResponse200ResultStatus] = { 'already_invoiced', 'finally_invoiced', 'nothing_to_bill', 'preview', 'suspended',  }

def check_preview_end_user_invoice_response_200_result_status(value: str) -> PreviewEndUserInvoiceResponse200ResultStatus:
    if value in PREVIEW_END_USER_INVOICE_RESPONSE_200_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PREVIEW_END_USER_INVOICE_RESPONSE_200_RESULT_STATUS_VALUES!r}")
