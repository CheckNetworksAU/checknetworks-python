from typing import Literal

BillingInvoiceLineServiceTypeType2Type1 = Literal['data_service', 'fax_plan', 'transit_service', 'trunk', 'vpn_user']

BILLING_INVOICE_LINE_SERVICE_TYPE_TYPE_2_TYPE_1_VALUES: set[BillingInvoiceLineServiceTypeType2Type1] = { 'data_service', 'fax_plan', 'transit_service', 'trunk', 'vpn_user',  }

def check_billing_invoice_line_service_type_type_2_type_1(value: str) -> BillingInvoiceLineServiceTypeType2Type1:
    if value in BILLING_INVOICE_LINE_SERVICE_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BILLING_INVOICE_LINE_SERVICE_TYPE_TYPE_2_TYPE_1_VALUES!r}")
