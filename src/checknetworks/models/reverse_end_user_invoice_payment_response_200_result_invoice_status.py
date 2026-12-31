from typing import Literal

ReverseEndUserInvoicePaymentResponse200ResultInvoiceStatus = Literal['overdue', 'paid', 'unpaid', 'void']

REVERSE_END_USER_INVOICE_PAYMENT_RESPONSE_200_RESULT_INVOICE_STATUS_VALUES: set[ReverseEndUserInvoicePaymentResponse200ResultInvoiceStatus] = { 'overdue', 'paid', 'unpaid', 'void',  }

def check_reverse_end_user_invoice_payment_response_200_result_invoice_status(value: str) -> ReverseEndUserInvoicePaymentResponse200ResultInvoiceStatus:
    if value in REVERSE_END_USER_INVOICE_PAYMENT_RESPONSE_200_RESULT_INVOICE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REVERSE_END_USER_INVOICE_PAYMENT_RESPONSE_200_RESULT_INVOICE_STATUS_VALUES!r}")
