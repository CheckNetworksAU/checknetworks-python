from typing import Literal

SetInvoiceServiceServiceType = Literal['colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user']

SET_INVOICE_SERVICE_SERVICE_TYPE_VALUES: set[SetInvoiceServiceServiceType] = { 'colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user',  }

def check_set_invoice_service_service_type(value: str) -> SetInvoiceServiceServiceType:
    if value in SET_INVOICE_SERVICE_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SET_INVOICE_SERVICE_SERVICE_TYPE_VALUES!r}")
