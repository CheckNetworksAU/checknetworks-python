from typing import Literal

RetailInvoiceSettingsFeeFreeMethodType2Type1 = Literal['bank_transfer', 'bpay', 'card', 'direct_debit']

RETAIL_INVOICE_SETTINGS_FEE_FREE_METHOD_TYPE_2_TYPE_1_VALUES: set[RetailInvoiceSettingsFeeFreeMethodType2Type1] = { 'bank_transfer', 'bpay', 'card', 'direct_debit',  }

def check_retail_invoice_settings_fee_free_method_type_2_type_1(value: str) -> RetailInvoiceSettingsFeeFreeMethodType2Type1:
    if value in RETAIL_INVOICE_SETTINGS_FEE_FREE_METHOD_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_INVOICE_SETTINGS_FEE_FREE_METHOD_TYPE_2_TYPE_1_VALUES!r}")
