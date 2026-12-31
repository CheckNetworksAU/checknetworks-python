from typing import Literal

UpdateRetailInvoiceSettingsBodyBillingDayRule = Literal['first', 'fixed', 'start_day']

UPDATE_RETAIL_INVOICE_SETTINGS_BODY_BILLING_DAY_RULE_VALUES: set[UpdateRetailInvoiceSettingsBodyBillingDayRule] = { 'first', 'fixed', 'start_day',  }

def check_update_retail_invoice_settings_body_billing_day_rule(value: str) -> UpdateRetailInvoiceSettingsBodyBillingDayRule:
    if value in UPDATE_RETAIL_INVOICE_SETTINGS_BODY_BILLING_DAY_RULE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_RETAIL_INVOICE_SETTINGS_BODY_BILLING_DAY_RULE_VALUES!r}")
