from typing import Literal

RetailInvoiceType = Literal['retail_invoice']

RETAIL_INVOICE_TYPE_VALUES: set[RetailInvoiceType] = { 'retail_invoice',  }

def check_retail_invoice_type(value: str) -> RetailInvoiceType:
    if value in RETAIL_INVOICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_INVOICE_TYPE_VALUES!r}")
