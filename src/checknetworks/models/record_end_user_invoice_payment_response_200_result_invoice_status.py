from typing import Literal

RecordEndUserInvoicePaymentResponse200ResultInvoiceStatus = Literal['overdue', 'paid', 'unpaid']

RECORD_END_USER_INVOICE_PAYMENT_RESPONSE_200_RESULT_INVOICE_STATUS_VALUES: set[RecordEndUserInvoicePaymentResponse200ResultInvoiceStatus] = { 'overdue', 'paid', 'unpaid',  }

def check_record_end_user_invoice_payment_response_200_result_invoice_status(value: str) -> RecordEndUserInvoicePaymentResponse200ResultInvoiceStatus:
    if value in RECORD_END_USER_INVOICE_PAYMENT_RESPONSE_200_RESULT_INVOICE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORD_END_USER_INVOICE_PAYMENT_RESPONSE_200_RESULT_INVOICE_STATUS_VALUES!r}")
