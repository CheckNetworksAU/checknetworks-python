from typing import Literal

GetInvoiceFormat = Literal['csv']

GET_INVOICE_FORMAT_VALUES: set[GetInvoiceFormat] = { 'csv',  }

def check_get_invoice_format(value: str) -> GetInvoiceFormat:
    if value in GET_INVOICE_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_INVOICE_FORMAT_VALUES!r}")
