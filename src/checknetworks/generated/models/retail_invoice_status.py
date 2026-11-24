from typing import Literal

RetailInvoiceStatus = Literal['held', 'overdue', 'paid', 'unpaid', 'void']

RETAIL_INVOICE_STATUS_VALUES: set[RetailInvoiceStatus] = { 'held', 'overdue', 'paid', 'unpaid', 'void',  }

def check_retail_invoice_status(value: str) -> RetailInvoiceStatus:
    if value in RETAIL_INVOICE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_INVOICE_STATUS_VALUES!r}")
