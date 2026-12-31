from typing import Literal

UpdateRetailInvoiceSettingsBodyAddedServices = Literal['at_once', 'next_bill']

UPDATE_RETAIL_INVOICE_SETTINGS_BODY_ADDED_SERVICES_VALUES: set[UpdateRetailInvoiceSettingsBodyAddedServices] = { 'at_once', 'next_bill',  }

def check_update_retail_invoice_settings_body_added_services(value: str) -> UpdateRetailInvoiceSettingsBodyAddedServices:
    if value in UPDATE_RETAIL_INVOICE_SETTINGS_BODY_ADDED_SERVICES_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_RETAIL_INVOICE_SETTINGS_BODY_ADDED_SERVICES_VALUES!r}")
