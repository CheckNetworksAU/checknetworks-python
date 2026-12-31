from typing import Literal

BillingInvoiceLineServiceTypeType3Type1 = Literal['colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user']

BILLING_INVOICE_LINE_SERVICE_TYPE_TYPE_3_TYPE_1_VALUES: set[BillingInvoiceLineServiceTypeType3Type1] = { 'colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user',  }

def check_billing_invoice_line_service_type_type_3_type_1(value: str) -> BillingInvoiceLineServiceTypeType3Type1:
    if value in BILLING_INVOICE_LINE_SERVICE_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BILLING_INVOICE_LINE_SERVICE_TYPE_TYPE_3_TYPE_1_VALUES!r}")
