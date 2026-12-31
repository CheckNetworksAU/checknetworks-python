from typing import Literal

GetInvoiceServiceServiceType = Literal['colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user']

GET_INVOICE_SERVICE_SERVICE_TYPE_VALUES: set[GetInvoiceServiceServiceType] = { 'colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user',  }

def check_get_invoice_service_service_type(value: str) -> GetInvoiceServiceServiceType:
    if value in GET_INVOICE_SERVICE_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_INVOICE_SERVICE_SERVICE_TYPE_VALUES!r}")
