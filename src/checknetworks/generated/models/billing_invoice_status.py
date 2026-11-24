from typing import Literal

BillingInvoiceStatus = Literal['overdue', 'paid', 'unpaid', 'void']

BILLING_INVOICE_STATUS_VALUES: set[BillingInvoiceStatus] = { 'overdue', 'paid', 'unpaid', 'void',  }

def check_billing_invoice_status(value: str) -> BillingInvoiceStatus:
    if value in BILLING_INVOICE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BILLING_INVOICE_STATUS_VALUES!r}")
