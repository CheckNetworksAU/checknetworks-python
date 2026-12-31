from typing import Literal

RetailInvoiceSettingsBillingDayRule = Literal['first', 'fixed', 'start_day']

RETAIL_INVOICE_SETTINGS_BILLING_DAY_RULE_VALUES: set[RetailInvoiceSettingsBillingDayRule] = { 'first', 'fixed', 'start_day',  }

def check_retail_invoice_settings_billing_day_rule(value: str) -> RetailInvoiceSettingsBillingDayRule:
    if value in RETAIL_INVOICE_SETTINGS_BILLING_DAY_RULE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_INVOICE_SETTINGS_BILLING_DAY_RULE_VALUES!r}")
