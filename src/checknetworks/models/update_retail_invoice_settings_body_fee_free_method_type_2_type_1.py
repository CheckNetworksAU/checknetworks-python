from typing import Literal

UpdateRetailInvoiceSettingsBodyFeeFreeMethodType2Type1 = Literal['bank_transfer', 'bpay', 'card', 'direct_debit']

UPDATE_RETAIL_INVOICE_SETTINGS_BODY_FEE_FREE_METHOD_TYPE_2_TYPE_1_VALUES: set[UpdateRetailInvoiceSettingsBodyFeeFreeMethodType2Type1] = { 'bank_transfer', 'bpay', 'card', 'direct_debit',  }

def check_update_retail_invoice_settings_body_fee_free_method_type_2_type_1(value: str) -> UpdateRetailInvoiceSettingsBodyFeeFreeMethodType2Type1:
    if value in UPDATE_RETAIL_INVOICE_SETTINGS_BODY_FEE_FREE_METHOD_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_RETAIL_INVOICE_SETTINGS_BODY_FEE_FREE_METHOD_TYPE_2_TYPE_1_VALUES!r}")
