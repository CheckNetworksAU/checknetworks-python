from typing import Literal

RetailInvoiceSettingsDefaultInvoiceFormat = Literal['detailed', 'summary']

RETAIL_INVOICE_SETTINGS_DEFAULT_INVOICE_FORMAT_VALUES: set[RetailInvoiceSettingsDefaultInvoiceFormat] = { 'detailed', 'summary',  }

def check_retail_invoice_settings_default_invoice_format(value: str) -> RetailInvoiceSettingsDefaultInvoiceFormat:
    if value in RETAIL_INVOICE_SETTINGS_DEFAULT_INVOICE_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_INVOICE_SETTINGS_DEFAULT_INVOICE_FORMAT_VALUES!r}")
