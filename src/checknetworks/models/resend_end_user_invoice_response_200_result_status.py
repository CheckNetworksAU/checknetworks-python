from typing import Literal

ResendEndUserInvoiceResponse200ResultStatus = Literal['sent']

RESEND_END_USER_INVOICE_RESPONSE_200_RESULT_STATUS_VALUES: set[ResendEndUserInvoiceResponse200ResultStatus] = { 'sent',  }

def check_resend_end_user_invoice_response_200_result_status(value: str) -> ResendEndUserInvoiceResponse200ResultStatus:
    if value in RESEND_END_USER_INVOICE_RESPONSE_200_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RESEND_END_USER_INVOICE_RESPONSE_200_RESULT_STATUS_VALUES!r}")
