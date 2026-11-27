from typing import Literal

BillingInvoiceType = Literal['invoice']

BILLING_INVOICE_TYPE_VALUES: set[BillingInvoiceType] = { 'invoice',  }

def check_billing_invoice_type(value: str) -> BillingInvoiceType:
    if value in BILLING_INVOICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BILLING_INVOICE_TYPE_VALUES!r}")
