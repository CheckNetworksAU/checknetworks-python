from typing import Literal

CreditEndUserInvoiceResponse202ResultStatus = Literal['queued']

CREDIT_END_USER_INVOICE_RESPONSE_202_RESULT_STATUS_VALUES: set[CreditEndUserInvoiceResponse202ResultStatus] = { 'queued',  }

def check_credit_end_user_invoice_response_202_result_status(value: str) -> CreditEndUserInvoiceResponse202ResultStatus:
    if value in CREDIT_END_USER_INVOICE_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREDIT_END_USER_INVOICE_RESPONSE_202_RESULT_STATUS_VALUES!r}")
