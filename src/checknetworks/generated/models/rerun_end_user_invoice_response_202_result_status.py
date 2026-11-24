from typing import Literal

RerunEndUserInvoiceResponse202ResultStatus = Literal['queued']

RERUN_END_USER_INVOICE_RESPONSE_202_RESULT_STATUS_VALUES: set[RerunEndUserInvoiceResponse202ResultStatus] = { 'queued',  }

def check_rerun_end_user_invoice_response_202_result_status(value: str) -> RerunEndUserInvoiceResponse202ResultStatus:
    if value in RERUN_END_USER_INVOICE_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RERUN_END_USER_INVOICE_RESPONSE_202_RESULT_STATUS_VALUES!r}")
