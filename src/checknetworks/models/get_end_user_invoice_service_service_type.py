from typing import Literal

GetEndUserInvoiceServiceServiceType = Literal['colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user']

GET_END_USER_INVOICE_SERVICE_SERVICE_TYPE_VALUES: set[GetEndUserInvoiceServiceServiceType] = { 'colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user',  }

def check_get_end_user_invoice_service_service_type(value: str) -> GetEndUserInvoiceServiceServiceType:
    if value in GET_END_USER_INVOICE_SERVICE_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_END_USER_INVOICE_SERVICE_SERVICE_TYPE_VALUES!r}")
