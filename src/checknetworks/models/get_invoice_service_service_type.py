from typing import Literal

GetInvoiceServiceServiceType = Literal['data_service', 'fax_plan', 'transit_service', 'trunk', 'vpn_user']

GET_INVOICE_SERVICE_SERVICE_TYPE_VALUES: set[GetInvoiceServiceServiceType] = { 'data_service', 'fax_plan', 'transit_service', 'trunk', 'vpn_user',  }

def check_get_invoice_service_service_type(value: str) -> GetInvoiceServiceServiceType:
    if value in GET_INVOICE_SERVICE_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_INVOICE_SERVICE_SERVICE_TYPE_VALUES!r}")
