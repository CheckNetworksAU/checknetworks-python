from typing import Literal

RetailInvoiceAdvanceBillType3Type1 = Literal['added', 'first']

RETAIL_INVOICE_ADVANCE_BILL_TYPE_3_TYPE_1_VALUES: set[RetailInvoiceAdvanceBillType3Type1] = { 'added', 'first',  }

def check_retail_invoice_advance_bill_type_3_type_1(value: str) -> RetailInvoiceAdvanceBillType3Type1:
    if value in RETAIL_INVOICE_ADVANCE_BILL_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_INVOICE_ADVANCE_BILL_TYPE_3_TYPE_1_VALUES!r}")
