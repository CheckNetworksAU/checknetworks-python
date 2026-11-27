from typing import Literal

RetailInvoiceSettingsDefaultInvoiceDelivery = Literal['email', 'none', 'post']

RETAIL_INVOICE_SETTINGS_DEFAULT_INVOICE_DELIVERY_VALUES: set[RetailInvoiceSettingsDefaultInvoiceDelivery] = { 'email', 'none', 'post',  }

def check_retail_invoice_settings_default_invoice_delivery(value: str) -> RetailInvoiceSettingsDefaultInvoiceDelivery:
    if value in RETAIL_INVOICE_SETTINGS_DEFAULT_INVOICE_DELIVERY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_INVOICE_SETTINGS_DEFAULT_INVOICE_DELIVERY_VALUES!r}")
