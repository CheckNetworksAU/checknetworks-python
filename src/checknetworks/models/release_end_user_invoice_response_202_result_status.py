from typing import Literal

ReleaseEndUserInvoiceResponse202ResultStatus = Literal['queued']

RELEASE_END_USER_INVOICE_RESPONSE_202_RESULT_STATUS_VALUES: set[ReleaseEndUserInvoiceResponse202ResultStatus] = { 'queued',  }

def check_release_end_user_invoice_response_202_result_status(value: str) -> ReleaseEndUserInvoiceResponse202ResultStatus:
    if value in RELEASE_END_USER_INVOICE_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RELEASE_END_USER_INVOICE_RESPONSE_202_RESULT_STATUS_VALUES!r}")
