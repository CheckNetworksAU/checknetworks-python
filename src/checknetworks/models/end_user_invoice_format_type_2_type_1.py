from typing import Literal

EndUserInvoiceFormatType2Type1 = Literal['detailed', 'summary']

END_USER_INVOICE_FORMAT_TYPE_2_TYPE_1_VALUES: set[EndUserInvoiceFormatType2Type1] = { 'detailed', 'summary',  }

def check_end_user_invoice_format_type_2_type_1(value: str) -> EndUserInvoiceFormatType2Type1:
    if value in END_USER_INVOICE_FORMAT_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_INVOICE_FORMAT_TYPE_2_TYPE_1_VALUES!r}")
