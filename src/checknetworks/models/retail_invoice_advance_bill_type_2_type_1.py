from typing import Literal

RetailInvoiceAdvanceBillType2Type1 = Literal['added', 'first']

RETAIL_INVOICE_ADVANCE_BILL_TYPE_2_TYPE_1_VALUES: set[RetailInvoiceAdvanceBillType2Type1] = { 'added', 'first',  }

def check_retail_invoice_advance_bill_type_2_type_1(value: str) -> RetailInvoiceAdvanceBillType2Type1:
    if value in RETAIL_INVOICE_ADVANCE_BILL_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_INVOICE_ADVANCE_BILL_TYPE_2_TYPE_1_VALUES!r}")
