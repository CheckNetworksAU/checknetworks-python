from typing import Literal

UpdateRetailInvoiceSettingsBodyDefaultInvoiceDelivery = Literal['email', 'none', 'post']

UPDATE_RETAIL_INVOICE_SETTINGS_BODY_DEFAULT_INVOICE_DELIVERY_VALUES: set[UpdateRetailInvoiceSettingsBodyDefaultInvoiceDelivery] = { 'email', 'none', 'post',  }

def check_update_retail_invoice_settings_body_default_invoice_delivery(value: str) -> UpdateRetailInvoiceSettingsBodyDefaultInvoiceDelivery:
    if value in UPDATE_RETAIL_INVOICE_SETTINGS_BODY_DEFAULT_INVOICE_DELIVERY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_RETAIL_INVOICE_SETTINGS_BODY_DEFAULT_INVOICE_DELIVERY_VALUES!r}")
