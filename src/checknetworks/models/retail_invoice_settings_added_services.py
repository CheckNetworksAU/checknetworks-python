from typing import Literal

RetailInvoiceSettingsAddedServices = Literal['at_once', 'next_bill']

RETAIL_INVOICE_SETTINGS_ADDED_SERVICES_VALUES: set[RetailInvoiceSettingsAddedServices] = { 'at_once', 'next_bill',  }

def check_retail_invoice_settings_added_services(value: str) -> RetailInvoiceSettingsAddedServices:
    if value in RETAIL_INVOICE_SETTINGS_ADDED_SERVICES_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_INVOICE_SETTINGS_ADDED_SERVICES_VALUES!r}")
