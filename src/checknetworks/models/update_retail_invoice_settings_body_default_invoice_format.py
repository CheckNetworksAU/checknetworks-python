from typing import Literal

UpdateRetailInvoiceSettingsBodyDefaultInvoiceFormat = Literal['detailed', 'summary']

UPDATE_RETAIL_INVOICE_SETTINGS_BODY_DEFAULT_INVOICE_FORMAT_VALUES: set[UpdateRetailInvoiceSettingsBodyDefaultInvoiceFormat] = { 'detailed', 'summary',  }

def check_update_retail_invoice_settings_body_default_invoice_format(value: str) -> UpdateRetailInvoiceSettingsBodyDefaultInvoiceFormat:
    if value in UPDATE_RETAIL_INVOICE_SETTINGS_BODY_DEFAULT_INVOICE_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_RETAIL_INVOICE_SETTINGS_BODY_DEFAULT_INVOICE_FORMAT_VALUES!r}")
