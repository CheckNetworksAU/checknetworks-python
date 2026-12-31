from typing import Literal

InvoiceServiceServiceTypeType3Type1 = Literal['colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user']

INVOICE_SERVICE_SERVICE_TYPE_TYPE_3_TYPE_1_VALUES: set[InvoiceServiceServiceTypeType3Type1] = { 'colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user',  }

def check_invoice_service_service_type_type_3_type_1(value: str) -> InvoiceServiceServiceTypeType3Type1:
    if value in INVOICE_SERVICE_SERVICE_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INVOICE_SERVICE_SERVICE_TYPE_TYPE_3_TYPE_1_VALUES!r}")
