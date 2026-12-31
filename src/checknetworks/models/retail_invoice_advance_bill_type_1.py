from typing import Literal

RetailInvoiceAdvanceBillType1 = Literal['added', 'first']

RETAIL_INVOICE_ADVANCE_BILL_TYPE_1_VALUES: set[RetailInvoiceAdvanceBillType1] = { 'added', 'first',  }

def check_retail_invoice_advance_bill_type_1(value: str) -> RetailInvoiceAdvanceBillType1:
    if value in RETAIL_INVOICE_ADVANCE_BILL_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_INVOICE_ADVANCE_BILL_TYPE_1_VALUES!r}")
